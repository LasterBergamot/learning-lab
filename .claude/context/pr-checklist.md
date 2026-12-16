# Before and while creating a PR

Read by the `create-pr` and `triage-dependabot` skills. The skills hold the procedure; this
file holds the values. This is a solo learning repo, so the checklist is light.

## Repo and branches

- **Repo:** `LasterBergamot/learning-lab`. **Base branch:** `main`.
- **Branch names:** `lab/<track>-<lab>`, `assess/<subject>-<level>`, `docs/<topic>`, `chore/<topic>`.
- **Protected:** none yet. Direct pushes to `main` are fine for notes; use a PR when a change
  spans several labs or touches `.claude/`, `scripts/` or `.github/`.
- **Merge method:** squash, except template sync PRs (branch `template-sync`): those use a
  merge commit (`gh pr merge --merge`), so the next sync knows what is already in. **Commit subjects:** imperative, sentence case, no prefix
  (e.g. "Add the TLS lab brief").

## Dependabot

- `.github/dependabot.yml` covers the skills from `ai-common` (`apm`) and the GitHub Actions,
  weekly. The labs are left out: they pin their own toolchains (`mise.toml`, lock files) and are
  not maintained products. Alerts: `gh api repos/LasterBergamot/learning-lab/dependabot/alerts`.
- **Core dependencies:** none.
- **APM packages:** Dependabot updates only `apm.yml` and `apm.lock.yaml`. Run
  `apm install --force` on its branch, review `git diff .claude/` and commit the result; the `Scripts and docs` check fails
  until then.
- **Template first:** in a repo made from the template, run `bash scripts/template-sync.sh` before
  you work on a Dependabot PR. The sync usually brings the same update, and Dependabot then closes
  its PR by itself (`docs/Template.md`).

## Gates, in order

1. No lab code written by the AI: the diff's non-Markdown files under `labs/` are the learner's.
2. No secrets, private keys or state files in the diff (`*.key`, `*.pem`, `*.tfstate*`, `.env`).
3. `python3 scripts/check_docs.py` passes (links, Status lines, track links).
4. `bash -n scripts/*.sh`, `shellcheck scripts/*.sh` and `jq . .claude/settings.json` succeed.
5. Linux only: any script, setup step or lab instruction in the diff works on Linux with Docker
   and bash, with no Windows, Git Bash or Podman variants. CI runs on Ubuntu.

## Docs

- Run `update-documentation` (doc map: `.claude/context/docs.md`).
- No docs-touched CI check. A change to a lab's status should also run `roadmap-sync`.

## After a merge

Read by the `close-out` skill.

- **Plan:** none. Progress is each lab's `**Status:**` line and the graphs that `roadmap-sync`
  writes; only the learner changes a Status.
- **Log row:** none.
- **Then:** nothing is released or deployed.
