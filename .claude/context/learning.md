# Learning setup

Read by the learning skills (`learn`, `socratic-tutor`, `plan-lab`, `prereq-check`,
`assessment-prep`, `import-matrix`, `session-log`, `review-quiz`, `roadmap-sync`) and the `socratic-reviewer` agent
from `ai-common`. The skills hold the procedure; this file holds this repo's values.

## Paths

- **Graph pages:** the root `README.md` (its **Progress** section: one node per track) and every
  `labs/<track>/README.md` (one node per lab). There are no `docs/Home.md`, `docs/Learning-Paths.md`
  or `docs/Track-*.md` pages any more.
- **Root router:** `README.md` (what, how, prerequisites, Progress, a link to every track README)
- **Track pages:** `labs/<track>/README.md` (why it matters, prerequisites, the lab-level graph, lab table, References)
- **Lab READMEs:** `labs/<track>/<lab>/README.md` (the brief, with a `**Status:**` line and a References section)
- **Lab template:** `labs/_template/` (`README.md`, `NOTES.md`, `QUESTIONS.md`, `TEARDOWN.md`, `REVIEW.md`)
- **Assessments root:** `assessments/`, one subject per `assessments/<subject>/`
- **Assessment template:** `assessments/_template/` (`matrix.md`, `readiness.md`, `REVIEW.md`, `sessions/`, `mock/`)
- **Docs:** `docs/`, cross-cutting pages only (Setup, Platforms, Isolation, How-I-Learn, Tool-Landscape, Glossary, Review-Queue, Assessments). Plain Markdown in the repo, relative links; there is no wiki.
- **Review queue:** one file per lab, `labs/<track>/<lab>/REVIEW.md`, and per subject,
  `assessments/<subject>/REVIEW.md`; `docs/Review-Queue.md` holds the format and only the
  questions that belong to no single lab
- **Assessment heatmap:** `docs/Assessments.md`
- **Glossary:** `docs/Glossary.md`
- **Tool comparison:** `docs/Tool-Landscape.md`
- **Status command:** `python3 scripts/lab-status.py` from the repo root (`--track <id>` for
  one track, `--json` for everything). Read-only: labs in progress with where you stopped and
  the next step, due reviews, assessment readiness, the labs ready to start, and warnings.
  It reads the working tree plus `main` and every `lab/*` and `assess/*` branch, local and
  remote, with `git archive` (no checkout). It names the branch each lab or subject lives on,
  so `learn` sees work that isn't merged yet. Remote branches are as fresh as the last
  `git fetch`. `--no-branches` reads the working tree only.

## Tutor

- **Language:** English.
- **Hint ladder:** question → pointer → concept → doc link. Climb one rung at a time; say which
  rung you're on.
- **No-code rule:** never write lab code, config or infrastructure, not even pseudocode or a
  "corrected" copy. Exceptions: naming an API, command or flag; linking official docs; quoting
  and reading the learner's own code to ask about it.
- **Style:** one question at a time; ask for a prediction before a run; end a topic with
  "explain it back"; be explicit about vendor differences and send the learner to vendor docs.
- **Session pace and depth:** at the start of a lab session (`socratic-tutor`) or an
  assessment-prep session, the tutor asks both in one question: pace `fast` · `medium` ·
  `slow`, depth `thin` · `standard` · `thorough`. **Defaults: `fast` and `thin`** (they replace
  the skills' own defaults); the skills' definitions of each value apply. Ask it as a check on
  the default: say the session will run `fast` and `thin`, ask whether that's good, and name the
  other options with a few words on what each changes. Mark `fast` and `thin` as the default in
  a multiple-choice question. Never start on the default without asking, but skip what the
  learner already named. Pace sets how many questions and how soon the tutor climbs the hint
  ladder; depth sets what an answer must cover, how often the learner explains back, and
  (at `thin`) allows a shorter mock. The learner can change them mid-session. They are chosen
  per session, never stored as a profile (only in the session log's **Goal** text), and never
  relax the no-code rule, how a status moves, or `ready` only after a met mock answer.
- **Session progress line:** in an `assessment-prep` or a `socratic-tutor` session, every tutor
  message starts with one line that shows where the session is. Assessment prep, for example
  `▓▓░░░░░░░ blocks 2/9 · now: PE-05 · pace: fast · depth: thin · 25/46 can-explain (NOV 14/16 · INT 10/19 · ADV 1/11) · mock: —`.
  The bar and `blocks` count the coaching blocks in the session plan (filled = done); `now:` is
  the current block (a competency ID or row); `pace:` and `depth:` are the session's current
  values; the count is the competencies in scope at `can-explain` or better, overall and per
  level, from `readiness.md` plus today's changes; `mock:` is `—` until the mock is scored, then
  `<met>/<in scope> met`. A lab session, for example
  `▓▓░░░ milestones 2/5 · now: Break · pace: medium · depth: standard · goal: break the TLS chain`.
  One cell per milestone checkbox in the lab README, done when it is ticked or the learner says
  they finished it this session; `now:` is the current milestone; `goal:` is the session goal,
  shortened. A topic session without a lab has no milestones: no bar and no count, `now:` is
  the concept, pace, depth and goal stay. The line is worked out for each message and never
  stored: not in `readiness.md`, the lab README, the session log or the mock file, and the
  tutor never ticks a milestone itself.
- `CLAUDE.md` holds the same rules, and the output style `.claude/output-styles/socratic.md`
  sets them for every session.

## Sources

- Every online source used for a topic, track or lab (official docs, RFCs, specs, articles,
  roadmaps, videos) is added to the **References** section of the relevant README: the lab's
  `labs/<track>/<lab>/README.md`, or the track's `labs/<track>/README.md` for track-wide ones.
- One line per source: `- [Title](URL) — what it is for`. No duplicates; prefer official sources.
- Assessment sources go into `assessments/<subject>/README.md` under **References** (create the
  section if missing).

## Picking up a track or lab

- Before a track or lab starts, `prereq-check` runs: the prerequisites in this repo (track and
  lab READMEs, the graphs, their Status lines, NOTES, open questions, overdue review questions)
  and online sources for missing prerequisites. It proposes, the learner decides.
- **Entry point:** start Claude Code at the repo root and run `learn` (`/learn`, or
  `/learn <what you want>`). It shows where you stand, recommends, and hands over to the other
  skills. It moves the shell into the lab folder once a lab is chosen.
- **Recommendations:** at most 5, each with its reason (the graph, a done lab it builds on, an
  assessment gap, an open question, a web source) and its cost (tier, RAM, disk). They may
  include topics with no lab in any graph yet; those go through `plan-lab`.
- **Interview:** only about learning: what you want to understand or build, how deep, how
  much time you have for it. Asked in the session, never stored. Nothing about jobs or career
  goals is asked for or written down. What persists is what you pick, as a lab brief.

## Tracks

| Track id (`track:<id>`) | Name | Track page |
|---|---|---|
| `foundations` | Foundations | `labs/foundations/README.md` |
| `security` | Security | `labs/security/README.md` |
| `identity` | Identity and Access | `labs/identity/README.md` |
| `jvm` | JVM | `labs/jvm/README.md` |
| `testing` | Testing (needs `jvm` and `containers`) | `labs/testing/README.md` |
| `python` | Python | `labs/python/README.md` |
| `concurrency` | Concurrency Models | `labs/concurrency/README.md` |
| `mobile` | Mobile | `labs/mobile/README.md` |
| `containers` | Containers | `labs/containers/README.md` |
| `virtualization` | Virtualization | `labs/virtualization/README.md` |
| `orchestration` | Orchestration | `labs/orchestration/README.md` |
| `observability` | Observability | `labs/observability/README.md` |
| `iac` | Infrastructure as Code | `labs/iac/README.md` |
| `cloud` | Cloud | `labs/cloud/README.md` |
| `eventing` | Eventing and Streaming | `labs/eventing/README.md` |
| `data` | Data | `labs/data/README.md` |
| `distributed` | Distributed Systems | `labs/distributed/README.md` |
| `architecture` | Architecture and Craft | `labs/architecture/README.md` |
| `ai` | AI | `labs/ai/README.md` |
| `classics` | Classics | `labs/classics/README.md` |

A new track gets a folder `labs/<id>/` with a `README.md`, a row here, a node in the root
`README.md` graph and a `track:<id>` label (`.claude/context/issues.md`).

## Levels

- **Lab levels** (`level:*` labels): `level:1-understand`, `level:2-apply`, `level:3-build`,
  `level:4-teach`.
- **Assessment levels:** taken from each subject's `matrix.md` (e.g. Novice, Intermediate,
  Advanced). They are **cumulative**: a level includes everything below it.

## Platforms

- **Linux / Docker** only: the Omarchy VM (Try Omarchy for Windows: a QEMU guest, nested KVM,
  little free disk), bash. The setup works the same on any other Arch-based distro or any other
  Linux. Heavy labs don't fit the VM as it is: grow its RAM and disk first (`docs/Isolation.md`).
- Every lab README records "Tested on: Linux/Docker". Portability rules: `docs/Platforms.md` and
  `.claude/rules/labs.md`.

## Session logs

- **Labs:** append to `labs/<track>/<lab>/NOTES.md` under `## Session YYYY-MM-DD: <goal>`,
  newest last.
- **Assessments:** `assessments/<subject>/sessions/YYYY-MM-DD-<level>.md`, same fields.
- **Format:** one bullet per field, in this order and with these exact labels (the lab template's
  `NOTES.md` shows it; `scripts/lab-status.py` reads the last two):
  `- **Goal:**` (its text starts with the session's pace and depth: `- **Goal:** (fast, thin) …`) ·
  `- **What I can now explain:**` · `- **What I built or changed:**` ·
  `- **Misconceptions fixed:**` · `- **Still open:**` · `- **Where I stopped:**` ·
  `- **Next step:**`. Leave out a field only when there is nothing to say; never leave out
  **Where I stopped** and **Next step** while a lab is `learning` or `building`.
- Write in the learner's words: what they figured out, what's still open, and the next step.
- **Branches:** one branch per lab, `lab/<track>-<lab>` (`lab/ai-rag`), and one per assessment
  subject, `assess/<subject>-<level>`, where `<level>` is the target level in the subject's
  `readiness.md`, lowercased (`assess/prompt-engineering-advanced`). Made from `main`. `learn`
  checks the branch when a lab or subject is picked, and `session-log` before the checkpoint
  commit; both propose the switch and run it only after a go-ahead. Due reviews run on the
  review branch (Review queue, below); cross-cutting docs stay on the current branch. The other branch names are in
  `.claude/context/pr-checklist.md`.

## Review queue

- **Files:** each lab's `REVIEW.md` and each subject's `assessments/<subject>/REVIEW.md` (from
  `labs/_template/REVIEW.md` and `assessments/_template/REVIEW.md`; `session-log` creates a
  missing one), so a lab's questions travel with its branch. `docs/Review-Queue.md` holds
  only the questions that belong to no single lab.
- **Format:** in every file, the queue is the table between `<!-- review-queue:start -->`
  and `<!-- review-queue:end -->`, columns `Question | Lab/Competency | Next due | Interval |
  Last reviewed` (interval like `3d`; **Last reviewed** is `–` for a new row and today's date
  after each review: it is the format's `last` field, and it decides which branch's copy of a
  row is newest). Rows above the markers in `docs/Review-Queue.md` are examples; never
  edit them.
- **Due list:** `python3 scripts/lab-status.py --json` lists the due rows (`review_queue.due_rows`)
  from every file on every branch, each with its `file` and `branch`. `review-quiz` uses it.
- **Review branch:** `main`. `learn` offers to switch there before `review-quiz`. Due rows of a
  lab that isn't merged yet exist only on its branch and are reviewed there.
- **Intervals:** 1, 3, 7, 14, 30 days. A correct recall moves to the next interval; a miss
  goes back to 1 day. After 30 days a correct recall retires the question.

## Visualization

- **Source of truth:** the `**Status:**` line under the title of every lab README, one of
  `todo`, `learning`, `building`, `done`:
  `**Status:** learning · **Tier:** T1 · **Tested on:** Linux/Docker ✅`.
  Milestones map to it: understand → `learning`; build, break, fix → `building`; explain it
  back → `done`. The learner changes it, or `session-log` proposes the change. It is committed
  like any other edit, so it travels with git. GitHub issues, if any, are extras.
- **Graphs:** Mermaid in the root `README.md` Progress section (one node per track) and in every
  `labs/<track>/README.md` (one node per lab). Arrows mean "learn this first".
- **Node ids:** a track node's id is the track id (`foundations`); a lab node's id is the lab id
  with `-` replaced by `_` (lab `ml-math` → node `ml_math`). The id is how a node is matched
  to its row in the lab table, so the order of nodes and rows doesn't matter. A new lab gets
  its row and its node with that id together; `scripts/check_docs.py` (CI) fails on a node
  without a row or a row without a node.
- **Status classes:** `classDef todo`, `learning`, `building`, `done`, one `class <ids> <status>`
  line per status. A track node is `done` when all its labs are done, `learning`/`building`
  when any lab has started (the furthest along wins), otherwise `todo`. A planned lab without a
  folder counts as `todo`.
- **Generated blocks** sit between `<!-- roadmap-sync:start -->` and `<!-- roadmap-sync:end -->`.
  Only `roadmap-sync` edits inside them, and only the `class` lines.
- **Readiness heatmap** in `docs/Assessments.md`: statuses `not-started` ⬜, `learning` 🟨,
  `can-explain` 🟦, `ready` 🟩.
- GitHub's Mermaid renderer ignores `click` links, so a table under each graph links the lab
  READMEs. Keep each graph under about 40 nodes.
- `scripts/check_docs.py` (CI) fails on a lab README without a valid Status line.
