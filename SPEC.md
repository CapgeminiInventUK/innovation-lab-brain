# SPEC: AI & Innovation Lab second brain

Status: v0.1, 15 Dec 2026. Owners: the two lab leads. Change this file on a `rules/` branch with the other lead's review.

## Goal

One shared, evidence-linked record of all AI & Innovation Lab activity (in-flight and prospective projects, who is working on what and when, and what was decided), kept current from meeting transcripts and shown in a browser dashboard.

## Users

- The two lab leads, who ingest sources, correct the record and use the dashboard to plan.
- AI agents, which do the ingesting, maintain the pages and regenerate the dashboard, under [AGENTS.md](AGENTS.md).
- Later, possibly: lab members reading the dashboard. Not designed for yet.

## Scope

In:

- Projects, both in flight and prospective, with status, lab method stage, dates, milestones, team assignments, actions, decisions, risks and open questions.
- People in or around the lab: discipline, lab status (member, interested, alumni), assignments.
- Clients and sponsors, as far as needed to group projects.
- Meeting summaries as the main source type.
- A dashboard with overview, projects, roadmap (with people on each row), team sheet and meetings views.

Out:

- Performance management of any kind (reviews, appraisals, ratings). Not in this repository and not in any shared store.
- Commercial figures (rates, margins, prices) unless both leads agree.
- Raw transcripts in Git. They stay on the lead's laptop.
- Sending messages, emails or invites.

## Structure

```
innovation-lab-brain/
├── AGENTS.md            rules every agent follows
├── CLAUDE.md            Claude Code entry point (imports AGENTS.md)
├── CONTRIBUTING.md      branching strategy and ways of working
├── SPEC.md              this file
├── index.html           the dashboard (open by double-click)
├── dashboard/
│   ├── build.py         wiki -> generated files (Python standard library only)
│   ├── app.js           dashboard logic
│   ├── styles.css       Capgemini 2026 visual identity, dark theme
│   ├── data.js          GENERATED: data for the dashboard
│   └── brain.json       GENERATED: same data, the cache agents read first
├── raw-sources/         git-ignored originals (transcripts etc.)
├── wiki/                Obsidian vault
│   ├── index.md         GENERATED: every page by type
│   ├── log.md           append-only change log
│   ├── _templates/      page templates = the schema
│   ├── projects/  people/  clients/  meetings/  topics/
└── outputs/             briefs and reports made from the wiki
```

## Data model

Frontmatter is YAML. The build supports: `key: value`, quoted strings, inline lists `[a, b]`, block lists, and lists of maps (as in `team:` below). It does not support multi-line strings (`|`, `>`) or anchors. References to other pages are slugs or wikilinks (`jane-doe`, `"[[jane-doe]]"`).

### project

| Field | Required | Values |
| --- | --- | --- |
| `type` | yes | `project` |
| `title` | yes | Display name |
| `status` | yes | `prospective`, `qualifying`, `active`, `paused`, `completed`, `discontinued` |
| `stage` | no | `idea-qualification`, `assess-alliances`, `design-build`, `refine-invest-discontinue` |
| `client` | no | client slug |
| `lab_lead` | no | person slug of the accountable lead |
| `start`, `end` | no | `YYYY-MM-DD`. For prospects, the expected dates. |
| `likelihood` | no | `low`, `medium`, `high` (prospects only) |
| `next_step`, `next_date` | no | Next agreed step and its date |
| `team` | no | List of `{person, role, allocation, from, to}`. `from`/`to` default to the project dates. `allocation` is a percentage such as `50%`. |
| `milestones` | no | List of `{date, label}` |
| `tags`, `aliases`, `sources` | no | Lists |
| `updated` | yes | `YYYY-MM-DD` of the last content change |

Body sections read by the build: `## Actions` (table: Action, Owner, Due, Status, Source), `## Decisions` (Date, Decision, Source), `## Risks` (Risk, Impact, Owner, Mitigation, Status). Action status: `open`, `done`, `dropped`.

### person

`type: person`, `name`, `discipline` (for example AI engineering, UX design, data science, delivery), `role`, `lab_status` (`member`, `interested`, `alumni`), `joined_lab`, `skills` (list), `updated`. Assignments are recorded on projects, not on people, so there is one place to change.

The dashboard derives engagement from assignments and today's date:

- **Engaged:** member with an assignment covering today on a `qualifying` or `active` project.
- **Starting soon:** member with no current assignment but one starting within 30 days.
- **Available:** member with neither.
- **Interested:** `lab_status: interested`.
- **Alumni:** `lab_status: alumni` (hidden by default).

### client

`type: client`, `title`, `sector`, `relationship_owner` (person slug, optional), `aliases`, `updated`.

### meeting

`type: meeting`, `title`, `date`, `attendees` (list of slugs or names), `projects` (list of project slugs), `source` (path under `raw-sources/`), `ingested_by` (lead first name), `updated`. Body: Summary, Decisions, Actions, Risks, Dates mentioned, Open questions.

### topic

`type: topic`, `title`, `tags`, `aliases`, `updated`. For assets, accelerators, methods and themes that cut across projects.

## Rules

See [AGENTS.md](AGENTS.md). The essentials: raw sources are read-only and not committed; every claim traces to a source; facts, reported claims, proposals and inferences are labelled; gaps are `not established`; the agent proposes and a lead approves; every change is logged; generated files are never hand-edited.

## Acceptance criteria

1. `python dashboard/build.py` runs with Python 3.10+ and no installed packages, and exits non-zero on errors (unknown type, missing required field, duplicate slug, broken reference).
2. `python dashboard/build.py --check` exits non-zero if any generated file is out of date. CI runs it on every PR.
3. CI fails if any file under `raw-sources/` other than the README and folder markers is tracked.
4. `index.html` opens by double-click with no server and shows: overview, projects, roadmap, team and meetings views.
5. Every project appears in the projects view; every project with a start or end date appears on the roadmap with its assigned people on the row.
6. Every person appears on the team sheet with a derived engagement state.
7. Every wiki page appears in `wiki/index.md`, grouped by type with counts.
8. Every change has a `wiki/log.md` entry in the standard format.
9. The dashboard follows the Capgemini Visual Identity 2026 digest (dark theme, Ubuntu Sans, blue-led palette).

## Non-goals

- A hosted web app, login or database.
- Real-time sync. Sync is Git: pull, branch, PR, merge.
- Replacing official resourcing or finance systems. This is the lab's working view.

## Open questions

- GitHub usernames for `.github/CODEOWNERS`: not established.
- Whether Ubuntu Sans may be loaded from Google Fonts on Capgemini laptops, or should be bundled: not established. The dashboard falls back to system fonts.
- Brand discrepancies between the playbook and the Invent skills (secondary colours, Group blue) are unresolved; the dashboard follows the playbook.
