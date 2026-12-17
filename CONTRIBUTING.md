# Ways of working and branching strategy

For the two lab leads (Chris Currie and Massimo Feliciello) and the agents working with them. Agents follow the short version of these rules in [AGENTS.md](AGENTS.md#9-git).

## Summary

- `main` is always correct and is what the dashboard shows. Nobody commits to it directly.
- Every change goes on a **short-lived branch** and reaches `main` through a **pull request (PR)**.
- **Light review:** routine wiki changes can be merged by their author after reading the diff. Changes to the rules, the schema or the front end need the other lead's approval.
- Keep branches small and merge them the same day where possible. The longer a branch lives, the more it conflicts.

## Branch types

| Prefix | Use for | Example | Review |
| --- | --- | --- | --- |
| `ingest/` | Adding one or more meeting transcripts or other sources | `ingest/2026-12-10-sponsor-kickoff` | Self-merge after reading the diff |
| `update/` | Manual corrections: dates, assignments, status, people | `update/roadmap-q1-dates` | Self-merge after reading the diff |
| `outputs/` | Briefs, reports and plans in `outputs/` | `outputs/q1-portfolio-brief` | Self-merge |
| `dash/` | Front end or build script (`index.html`, `dashboard/`) | `dash/roadmap-zoom` | **Other lead approves** |
| `rules/` | `AGENTS.md`, `SPEC.md`, this file, templates, `.github/` | `rules/add-decision-type` | **Other lead approves** |
| `fix/` | Repairing a broken build or bad merge | `fix/broken-links-after-rename` | Self-merge, tell the other lead |

Name the branch after the change, not the person. Lower-case, hyphens, no spaces.

## The daily loop

1. **Start from fresh `main`.**
   ```
   git switch main
   git pull --ff-only
   git switch -c ingest/2026-12-15-steering-call
   ```
2. **Work with the agent.** Give it the transcript and follow its checkpoint questions (see [AGENTS.md section 6](AGENTS.md#6-ingesting-a-meeting-transcript-the-main-workflow)). Approve or correct what it proposes.
3. **Check the build.** The agent runs `python dashboard/build.py`. Open `index.html` and check the views look right.
4. **Commit.** One logical change per commit, message `<type>: <what changed>`.
5. **Bring the branch up to date and push.**
   ```
   git fetch origin
   git rebase origin/main
   python dashboard/build.py
   git push -u origin HEAD
   ```
6. **Open a PR** on GitHub (or ask the agent to). Use the PR template checklist.
7. **Review the diff yourself**, every line of wiki change. For `dash/` and `rules/` PRs, request the other lead's review.
8. **Squash and merge**, then delete the branch. Everyone pulls `main` before their next change.

You can do all of this from VS Code's Source Control panel instead of typing commands.

## When both leads change the same thing

Conflicts will happen, mostly in a few files. What to do:

| File | What to do |
| --- | --- |
| `wiki/log.md` | Nothing. It uses Git's `union` merge (see `.gitattributes`), so both sets of entries are kept. Check the result reads in date order. |
| `wiki/index.md`, `dashboard/data.js`, `dashboard/brain.json` | Generated. Take either side (`git checkout --theirs <file>`), run `python dashboard/build.py`, then `git add` the regenerated files and continue the rebase. Never hand-merge them. |
| A wiki page (for example a project) | Real disagreement or overlapping facts. Ask the agent to explain both sides; keep both facts if both are sourced; talk to the other lead if it is a judgement call. |
| `AGENTS.md`, templates, front end | Resolve together. These are shared rules. |

Habits that keep conflicts rare:

- Pull `main` before starting, and merge the same day.
- One branch per meeting or topic, not a week's worth of ingests.
- If you know you will both touch the same project (for example after a shared meeting), agree who ingests it. The second lead adds their view as a follow-up `update/` branch.

## Who ingests what

- Each lead ingests the meetings they attended or hold the transcript for. The raw transcript stays on that lead's laptop (`raw-sources/` is git-ignored); the meeting page records `ingested_by`, so the other lead knows who to ask for the original.
- For a meeting you both attended, the lead who ran it ingests it.
- Corrections to a page someone else wrote are welcome: do them on an `update/` branch and mention the other lead in the PR.

## Commit messages

```
<type>: <what changed, in the present tense>

<optional: why, and anything the reviewer should check>
```

Types match the branch prefixes: `ingest`, `update`, `outputs`, `dash`, `rules`, `fix`. Examples:

- `ingest: 2026-12-10 kick-off with sponsor`
- `update: move prototype demo to 2027-02-06`
- `dash: add allocation bars to roadmap rows`

## What never goes in a commit

- Anything under `raw-sources/` (transcripts, client files). It is git-ignored; never force-add it.
- Performance reviews, appraisals, ratings, health or personal circumstances, compensation. Not in Git and not in any shared store.
- Credentials, tokens, keys.
- Rates, margins, prices and deal values unless both leads agree it is needed.

If something sensitive is committed by mistake, do not try to fix it with a new commit alone: tell the other lead straight away. Removing it from history needs a coordinated rewrite, and if it was pushed, treat it as disclosed and raise it through the normal security route.

## Repository settings (GitHub, to set once)

To be set by an org admin. Recommended, not yet applied:

1. **Branch protection on `main`:** require a pull request before merging; require status checks to pass (the `build-check` workflow); block force pushes and deletion.
2. **Code owners:** fill in both leads' GitHub usernames in `.github/CODEOWNERS` and tick "Require review from Code Owners". That makes the other lead's approval mandatory for `dash/` and `rules/` style changes while leaving wiki changes self-mergeable.
3. **Merge method:** allow squash merge only; delete head branches automatically.

## Tools

| Tool | Status | Why |
| --- | --- | --- |
| Git and a GitHub account in CapgeminiInventUK | Essential | Version history and PRs |
| Claude desktop app (Code tab) or another approved agent | Essential | Does the ingesting and building |
| Python 3.10 or later | Essential | Runs `dashboard/build.py`. Standard library only, nothing to install. |
| VS Code | Recommended | Read diffs, resolve conflicts, Source Control panel |
| Obsidian | Optional | Open `wiki/` as a vault for the link graph and templates |
