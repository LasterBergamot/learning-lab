#!/usr/bin/env python3
"""Print where the learner stands: labs in progress, due reviews, what is ready to start. Stdlib only.

The `learn` skill (from ai-common) runs this at the start of a session instead of reading every
README itself. It reads, and never writes:

- every track README (`labs/<track>/README.md`): the lab graph between the `roadmap-sync`
  markers and the lab table under it. A graph node's id is its lab's id with `-` replaced by
  `_` (lab `ml-math` is node `ml_math`), so order doesn't matter; `scripts/check_docs.py`
  checks that every node has a row and every row a node;
- every lab folder (`labs/<track>/<lab>/`): the README's `**Status:**` and `**Tier:**`, the last
  `## Session YYYY-MM-DD: <goal>` entry in `NOTES.md` (its **Where I stopped** and **Next step**
  lines) and the unanswered rows in `QUESTIONS.md`;
- the root `README.md` graph: which tracks come before which;
- the review files: each lab's `REVIEW.md`, each subject's `assessments/<subject>/REVIEW.md` and
  the shared `docs/Review-Queue.md` (cross-cutting questions); the rows whose **Next due** date
  has passed;
- `assessments/<subject>/readiness.md`: the competency statuses.

"Ready to start" means a lab that hasn't started whose predecessors in its track graph are all
`done`. Prerequisite tracks are shown next to it, not enforced: `prereq-check` judges those.

Every lab and assessment subject has its own branch (`lab/<track>-<lab>`, `assess/<subject>-<level>`),
so one checkout only holds its own progress. The script therefore reads the working tree (with
uncommitted changes) and also `main` and every `lab/*` and `assess/*` branch, local and on the
remote `main` tracks (not the template remote),
with `git archive`, never checking anything out. When a name exists both locally and on a
remote, the one with the newer commit is read. Remote branches are as fresh as the last
`git fetch`. Per lab, the copy furthest along wins (Status, then the last session date), and
the report names the branch it lives on. Review rows are merged by file and question, and the
copy with the latest **Last reviewed** date wins (a miss moves the due date back, so the due
date can't tell which copy is newer); each due row names its file and branch, so `review-quiz` knows where to
reschedule it. `--no-branches` reads the working tree only.

    python3 scripts/lab-status.py                 # the overview, from the repo root
    python3 scripts/lab-status.py --track ai      # one track only
    python3 scripts/lab-status.py --json          # everything, for tools
    python3 scripts/lab-status.py --no-branches   # this checkout only
"""

from __future__ import annotations

import argparse
import datetime as dt
import io
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from dataclasses import asdict, dataclass, field
from pathlib import Path

STATUSES = ("todo", "learning", "building", "done")
STATUS = re.compile(r"^\*\*Status:\*\*\s*(todo|learning|building|done)\b", re.MULTILINE)
TIER = re.compile(r"\*\*Tier:\*\*\s*(T\d)")
BLOCK = re.compile(r"<!-- roadmap-sync:start -->(.*?)<!-- roadmap-sync:end -->", re.DOTALL)
NODE = re.compile(r"^\s*([A-Za-z0-9_]+)\[")
HEADER = re.compile(r"^(```|%%|(flowchart|graph|classDef|class)\s)")
EDGE_PART = re.compile(r"^\s*([A-Za-z0-9_]+)")
LAB_ROW = re.compile(r"^\|\s*`([^`]+)`:\s*(.*?)\s*\|")
SESSION = re.compile(r"^## Session (\d{4}-\d{2}-\d{2})(?::\s*(.*))?$", re.MULTILINE)
FIELD = re.compile(r"^- \*\*([^*]+?):\*\*\s*(.*)$")
QUEUE = re.compile(r"<!-- review-queue:start -->(.*?)<!-- review-queue:end -->", re.DOTALL)
READINESS = ("not-started", "learning", "can-explain", "ready")
BASE_BRANCH = "main"
BRANCH_PREFIXES = ("lab/", "assess/")
ARCHIVED = ("labs", "assessments", "docs/Review-Queue.md", "README.md")  # what a branch is read for


@dataclass
class Lab:
    track: str
    id: str
    title: str
    status: str = "todo"
    folder: str | None = None
    tier: str | None = None
    after: list[str] = field(default_factory=list)  # lab ids that come first in the track graph
    last_session: str | None = None
    last_goal: str | None = None
    stopped: str | None = None
    next_step: str | None = None
    open_questions: int = 0
    branch: str | None = None  # where this copy was read: the current branch, or another one


@dataclass
class Track:
    id: str
    name: str
    status: str = "todo"
    after: list[str] = field(default_factory=list)  # track ids that come first in the root graph
    labs: list[Lab] = field(default_factory=list)


def node_id(lab_id: str) -> str:
    """The graph node id of a lab: its id with `-` replaced by `_` (Mermaid ids can't hold `-`)."""
    return lab_id.replace("-", "_")


def graph(text: str) -> tuple[list[str], list[tuple[str, str]]]:
    """Node ids in declaration order and the edges, from the first roadmap-sync block."""
    match = BLOCK.search(text)
    if not match:
        return [], []
    nodes: list[str] = []
    edges: list[tuple[str, str]] = []
    for line in match.group(1).splitlines():
        stripped = line.strip()
        if not stripped or HEADER.match(stripped):
            continue
        if "-->" in line:
            ids = [m.group(1) for part in line.split("-->") if (m := EDGE_PART.match(part))]
            edges += list(zip(ids, ids[1:]))
            continue
        if node := NODE.match(line):
            nodes.append(node.group(1))
    return nodes, edges


def sections(text: str) -> dict[str, str]:
    """`- **Field:** value` lines of a notes entry, with indented continuation lines joined."""
    fields: dict[str, str] = {}
    current = None
    for line in text.splitlines():
        if m := FIELD.match(line):
            current = m.group(1).strip().lower()
            fields[current] = m.group(2).strip()
        elif current and line.startswith("  ") and line.strip():
            fields[current] += " " + line.strip()
        elif not line.strip():
            continue
        else:
            current = None
    return fields


def read_notes(lab: Lab, folder: Path) -> None:
    """The last session entry of the lab's NOTES.md."""
    notes = folder / "NOTES.md"
    if not notes.exists():
        return
    text = notes.read_text(encoding="utf-8")
    entries = list(SESSION.finditer(text))
    if not entries:
        return
    last = entries[-1]
    lab.last_session, lab.last_goal = last.group(1), last.group(2)
    end = text.find("\n## ", last.end())
    fields = sections(text[last.end(): end if end != -1 else len(text)])
    lab.stopped = fields.get("where i stopped")
    lab.next_step = fields.get("next step")


def read_questions(lab: Lab, folder: Path) -> None:
    """Rows of QUESTIONS.md whose Answer cell is still empty."""
    path = folder / "QUESTIONS.md"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or set(cells[0]) <= set("-: ") or cells[0].lower() == "question":
            continue
        if cells[0].startswith("<"):
            continue  # the template's placeholder row
        if not cells[2] or cells[2].startswith("<"):
            lab.open_questions += 1


def read_track(root: Path, track_dir: Path, warnings: list[str]) -> Track:
    text = (track_dir / "README.md").read_text(encoding="utf-8")
    title = next((line[2:].strip() for line in text.splitlines() if line.startswith("# ")), track_dir.name)
    track = Track(id=track_dir.name, name=title.removesuffix(" Track"))
    nodes, edges = graph(text)
    rows = [(m.group(1), m.group(2)) for line in text.splitlines() if (m := LAB_ROW.match(line))]
    node_to_lab = {node_id(lab_id): lab_id for lab_id, _ in rows}
    for node in nodes:
        if node not in node_to_lab:
            warnings.append(f"labs/{track.id}/README.md: graph node {node} has no lab row (expected a row for lab id {node.replace('_', '-')})")
    for lab_id, _ in rows:
        if node_id(lab_id) not in nodes:
            warnings.append(f"labs/{track.id}/README.md: lab {lab_id} has no graph node {node_id(lab_id)}")
    labs = {lab_id: Lab(track=track.id, id=lab_id, title=title) for lab_id, title in rows}
    for src, dst in edges:
        if src in node_to_lab and dst in node_to_lab:
            labs[node_to_lab[dst]].after.append(node_to_lab[src])
    # Lab folders, including any that aren't in the table yet.
    for readme in sorted(track_dir.glob("*/README.md")):
        lab_id = readme.parent.name
        if lab_id.startswith("_"):
            continue
        lab = labs.setdefault(lab_id, Lab(track=track.id, id=lab_id, title=lab_id))
        if lab_id not in dict(rows):
            warnings.append(f"labs/{track.id}/{lab_id}/: has a folder but no row in the track table")
        body = readme.read_text(encoding="utf-8")
        lab.folder = readme.parent.relative_to(root).as_posix()
        if status := STATUS.search(body):
            lab.status = status.group(1)
        else:
            warnings.append(f"{lab.folder}/README.md: no valid **Status:** line, counted as todo")
        if tier := TIER.search(body):
            lab.tier = tier.group(1)
        read_notes(lab, readme.parent)
        read_questions(lab, readme.parent)
        if lab.status in ("learning", "building") and lab.last_session and not lab.next_step:
            warnings.append(f"{lab.folder}/NOTES.md: the last session has no **Next step:** line")
    track.labs = list(labs.values())
    return track


def track_status(track: Track) -> str:
    states = {lab.status for lab in track.labs}
    if track.labs and states == {"done"}:
        return "done"
    if "building" in states:
        return "building"
    if "learning" in states or "done" in states:
        return "learning"
    return "todo"


def review_files(root: Path) -> list[Path]:
    """The shared queue, then every lab's and every subject's REVIEW.md (the templates skipped)."""
    found = sorted(root.glob("labs/*/*/REVIEW.md")) + sorted(root.glob("assessments/*/REVIEW.md"))
    shared = root / "docs" / "Review-Queue.md"
    return ([shared] if shared.exists() else []) + [f for f in found if not any(part.startswith("_") for part in f.relative_to(root).parts)]


def review_rows(root: Path, branch: str | None) -> list[dict]:
    """The rows of every queue table: question, topic (lab or competency), next due, interval, file, branch."""
    rows = []
    for path in review_files(root):
        match = QUEUE.search(path.read_text(encoding="utf-8"))
        for line in (match.group(1) if match else "").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4 or cells[0].lower() == "question" or set(cells[0]) <= set("-: "):
                continue
            last = cells[4] if len(cells) > 4 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", cells[4]) else None
            rows.append({"question": cells[0], "topic": cells[1], "due": cells[2], "interval": cells[3],
                         "last_reviewed": last, "file": path.relative_to(root).as_posix(), "branch": branch})
    return rows


def due_date(row: dict) -> dt.date | None:
    try:
        return dt.date.fromisoformat(row["due"])
    except ValueError:
        return None


def review_queue(rows: list[dict], today: dt.date) -> dict:
    due_rows = sorted((r for r in rows if (d := due_date(r)) and d <= today), key=lambda r: r["due"])
    by_topic: dict[str, int] = {}
    for row in due_rows:
        by_topic[row["topic"]] = by_topic.get(row["topic"], 0) + 1
    return {"total": len(rows), "due": len(due_rows), "due_by_topic": by_topic, "due_rows": due_rows}


def assessments(root: Path) -> list[dict]:
    subjects = []
    base = root / "assessments"
    for readiness in sorted(base.glob("*/readiness.md")) if base.is_dir() else []:
        if readiness.parent.name.startswith("_"):
            continue
        text = readiness.read_text(encoding="utf-8")
        target = re.search(r"^Target level:\s*([^.\n]+)", text, re.MULTILINE)
        counts = {s: 0 for s in READINESS}
        for line in text.splitlines():
            if line.startswith("| `"):
                for status in READINESS:
                    if re.search(rf"\b{status}\b", line):
                        counts[status] += 1
                        break
        subjects.append({"subject": readiness.parent.name, "target": target.group(1).strip() if target else None, **counts})
    return subjects


@dataclass
class Scan:
    """Everything read from one tree: the working tree or one branch."""
    tracks: dict[str, Track]
    track_edges: list[tuple[str, str]]
    queue: list[dict]
    subjects: list[dict]
    warnings: list[str]


def scan(root: Path, branch: str | None) -> Scan:
    warnings: list[str] = []
    labs_dir = root / "labs"
    track_dirs = sorted(d for d in labs_dir.iterdir() if d.is_dir() and not d.name.startswith("_") and (d / "README.md").exists())
    tracks = {d.name: read_track(root, d, warnings) for d in track_dirs}
    for track in tracks.values():
        for lab in track.labs:
            lab.branch = branch
    root_readme = root / "README.md"
    _, track_edges = graph(root_readme.read_text(encoding="utf-8")) if root_readme.exists() else ([], [])
    subjects = [{**s, "branch": branch} for s in assessments(root)]
    return Scan(tracks, track_edges, review_rows(root, branch), subjects, warnings)


# --- Other branches ------------------------------------------------------------------------

def git(root: Path, *args: str) -> str | None:
    """A read-only git command's output, or None if git or the repo isn't there."""
    try:
        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None


def branches_to_read(root: Path, current: str | None) -> tuple[list[tuple[str, str]], list[str]]:
    """(name, ref) for main and every lab/assess branch but the current one, and warnings."""
    def tracked(name: str) -> bool:
        return name == BASE_BRANCH or name.startswith(BRANCH_PREFIXES)

    newest: dict[str, tuple[int, str]] = {}
    # Only this repo's own remote (the one main tracks), not e.g. the template remote's main.
    remote = (git(root, "config", "--get", f"branch.{BASE_BRANCH}.remote") or "origin").strip()
    for kind in ("refs/heads", f"refs/remotes/{remote}"):
        for line in (git(root, "for-each-ref", "--format=%(refname:short) %(committerdate:unix)", kind) or "").splitlines():
            ref, _, when = line.rpartition(" ")
            name = ref
            if kind != "refs/heads":
                if not ref.startswith(remote + "/"):
                    continue  # e.g. origin/HEAD, shown as just "origin"
                name = ref[len(remote) + 1:]
            if not tracked(name) or not when.isdigit():
                continue
            if name not in newest or int(when) > newest[name][0]:
                newest[name] = (int(when), ref)

    warnings = []
    if current and current in newest and newest[current][1] != current:
        behind = (git(root, "rev-list", "--count", f"HEAD..{newest[current][1]}") or "0").strip()
        if behind not in ("", "0"):
            warnings.append(f"{newest[current][1]} has {behind} commit(s) that {current} doesn't: pull before you go on")
    return [(name, ref) for name, (_, ref) in sorted(newest.items()) if name != current], warnings


def read_branch(root: Path, ref: str, into: Path) -> bool:
    """Extract the files the scan needs from a ref into a folder, without a checkout."""
    listed = git(root, "ls-tree", "--name-only", ref, "--", *ARCHIVED)
    paths = (listed or "").split()
    if "labs" not in paths:
        return False
    try:
        tar = subprocess.run(["git", "-C", str(root), "archive", "--format=tar", ref, "--", *paths], capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return False
    with tarfile.open(fileobj=io.BytesIO(tar)) as archive:
        try:
            archive.extractall(into, filter="data")
        except TypeError:  # Python without extraction filters
            archive.extractall(into)
    return True


def lab_rank(lab: Lab) -> tuple:
    return (STATUSES.index(lab.status), lab.last_session or "", lab.folder is not None)


def subject_rank(subject: dict) -> int:
    return sum(subject[s] * i for i, s in enumerate(READINESS))


def merge(base: Scan, other: Scan, branch: str) -> None:
    """Fold another branch's scan into the base: per lab and subject, the copy furthest along."""
    for track_id, track in other.tracks.items():
        if track_id not in base.tracks:
            base.tracks[track_id] = track
            continue
        labs = base.tracks[track_id].labs
        index = {lab.id: i for i, lab in enumerate(labs)}
        for lab in track.labs:
            if lab.id not in index:
                labs.append(lab)
            elif lab_rank(lab) > lab_rank(labs[index[lab.id]]):
                labs[index[lab.id]] = lab
    base.track_edges += [e for e in other.track_edges if e not in base.track_edges]

    queue = {(row["file"], row["question"]): row for row in base.queue}
    for row in other.queue:
        key = (row["file"], row["question"])
        mine = queue.get(key)
        # The copy reviewed last wins, not the later due date: a miss moves a row's due date
        # back, so the later date may be the older copy. Ties keep the current branch's copy.
        if mine is None or (row["last_reviewed"] or "") > (mine["last_reviewed"] or ""):
            queue[key] = row
    base.queue = list(queue.values())

    subjects = {s["subject"]: i for i, s in enumerate(base.subjects)}
    for subject in other.subjects:
        if subject["subject"] not in subjects:
            base.subjects.append(subject)
        elif subject_rank(subject) > subject_rank(base.subjects[subjects[subject["subject"]]]):
            base.subjects[subjects[subject["subject"]]] = subject

    base.warnings += [f"[{branch}] {w}" for w in other.warnings if w not in base.warnings]


def collect(root: Path, today: dt.date, branches: bool = True) -> dict:
    current = (git(root, "branch", "--show-current") or "").strip() or None
    data = scan(root, current)
    read: list[str] | None = None  # None: other branches weren't read
    if branches and current is not None:
        read = []
        others, warnings = branches_to_read(root, current)
        data.warnings += warnings
        for name, ref in others:
            with tempfile.TemporaryDirectory(prefix="lab-status-") as tmp:
                if read_branch(root, ref, Path(tmp)):
                    merge(data, scan(Path(tmp), name), name)
                    read.append(ref)

    tracks = data.tracks
    for track in tracks.values():
        track.status = track_status(track)
    for src, dst in data.track_edges:
        if dst in tracks and src not in tracks[dst].after:
            tracks[dst].after.append(src)

    ready = []
    for track in tracks.values():
        done = {lab.id for lab in track.labs if lab.status == "done"}
        for lab in track.labs:
            if lab.status == "todo" and all(a in done for a in lab.after):
                ready.append({
                    "track": track.id,
                    "lab": lab.id,
                    "title": lab.title,
                    "folder": lab.folder,
                    "builds_on": lab.after,
                    "tracks_not_done": [t for t in track.after if t in tracks and tracks[t].status != "done"],
                })
    return {
        "today": today.isoformat(),
        "current_branch": current,
        "branches_read": read,
        "tracks": [asdict(t) for t in tracks.values()],
        "in_progress": [asdict(lab) for t in tracks.values() for lab in t.labs if lab.status in ("learning", "building")],
        "done": [f"{lab.track}/{lab.id}" for t in tracks.values() for lab in t.labs if lab.status == "done"],
        "ready": ready,
        "review_queue": review_queue(data.queue, today),
        "assessments": data.subjects,
        "warnings": data.warnings,
    }


def text_report(data: dict, track: str | None) -> str:
    keep = (lambda t: t == track) if track else (lambda t: True)
    out = [f"Learning status ({data['today']})"]
    if data["current_branch"]:
        read = data["branches_read"]
        also = "other branches not read" if read is None else "also read: " + (", ".join(read) or "no other branch")
        out.append(f"On {data['current_branch']} (working tree); {also}")
    out.append("")

    def where(item: dict) -> str:
        branch = item.get("branch")
        if not branch:
            return ""
        return f" · on {branch}" + (" (current)" if branch == data["current_branch"] else "")

    out.append("In progress")
    in_progress = [lab for lab in data["in_progress"] if keep(lab["track"])]
    for lab in in_progress:
        session = f"last session {lab['last_session']}" if lab["last_session"] else "no session logged yet"
        if lab["last_goal"]:
            session += f": {lab['last_goal']}"
        out.append(f"  {lab['track']}/{lab['id']}  {lab['status']}  ({lab['folder']}){where(lab)} · {session}")
        if lab["stopped"]:
            out.append(f"    stopped: {lab['stopped']}")
        if lab["next_step"]:
            out.append(f"    next:    {lab['next_step']}")
        if lab["open_questions"]:
            out.append(f"    open questions: {lab['open_questions']}")
    if not in_progress:
        out.append("  none")

    queue = data["review_queue"]
    out += ["", f"Review queue: {queue['due']} due of {queue['total']}"]
    groups: dict[tuple[str, str, str | None], int] = {}
    for row in queue["due_rows"]:
        if keep(row["topic"].split("/")[0]):
            key = (row["topic"], row["file"], row["branch"])
            groups[key] = groups.get(key, 0) + 1
    for (topic, file, branch), n in sorted(groups.items(), key=lambda g: (g[0][0], g[0][1], g[0][2] or "")):
        out.append(f"  {topic}: {n}  ({file}){where({'branch': branch})}")

    if data["assessments"] and not track:
        out += ["", "Assessments"]
        for a in data["assessments"]:
            counts = ", ".join(f"{a[s]} {s}" for s in READINESS)
            out.append(f"  {a['subject']} (target {a['target'] or '?'}){where(a)}: {counts}")

    out += ["", "Ready to start (every earlier lab in the track graph is done)"]
    by_track: dict[str, list[dict]] = {}
    for item in data["ready"]:
        if keep(item["track"]):
            by_track.setdefault(item["track"], []).append(item)
    tracks = {t["id"]: t for t in data["tracks"]}
    for track_id, items in by_track.items():
        names = []
        for item in items:
            name = item["lab"]
            if item["builds_on"]:
                name += f" (after {', '.join(item['builds_on'])})"
            if item["folder"]:
                name += " [folder ready]"
            names.append(name)
        line = f"  {track_id}: {', '.join(names)}"
        pending = items[0]["tracks_not_done"]
        if pending:
            line += f"  · track prerequisites not done: {', '.join(f'{t} ({tracks[t]['status']})' for t in pending)}"
        out.append(line)
    if not by_track:
        out.append("  none")

    done = [d for d in data["done"] if keep(d.split("/")[0])]
    out += ["", f"Done: {', '.join(done) if done else 'none'}"]

    started = [t for t in data["tracks"] if t["status"] != "todo" and keep(t["id"])]
    if started:
        out.append("Tracks started: " + ", ".join(f"{t['id']} ({t['status']})" for t in started))

    if data["warnings"]:
        out += ["", "Warnings"] + [f"  {w}" for w in data["warnings"]]
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--track", help="show one track only (its id, e.g. ai)")
    parser.add_argument("--json", action="store_true", help="print everything as JSON")
    parser.add_argument("--no-branches", action="store_true", help="read this working tree only, not main and the lab/assess branches")
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today(), help="the date to judge due reviews by (YYYY-MM-DD)")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent, help="the repo root (default: this script's repo)")
    args = parser.parse_args()

    root = args.root.resolve()
    if not (root / "labs").is_dir():
        print(f"no labs/ folder under {root}", file=sys.stderr)
        return 1
    data = collect(root, args.today, branches=not args.no_branches)
    if args.track and args.track not in {t["id"] for t in data["tracks"]}:
        print(f"unknown track: {args.track}", file=sys.stderr)
        return 1
    print(json.dumps(data, indent=2) if args.json else text_report(data, args.track))
    return 0


if __name__ == "__main__":
    sys.exit(main())
