# innovation-lab-brain

The DF AI & Innovation Lab's shared second brain: a Git-tracked Markdown wiki of in-flight and prospective projects, the people working on them, and what was decided, kept current from meeting transcripts by an AI agent, with a dashboard to view it.

Maintained by the two lab leads. Internal to the lab.

| Read this | For |
| --- | --- |
| [AGENTS.md](AGENTS.md) | The rules every agent follows. Leads own it. |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Branching strategy and ways of working |
| [SPEC.md](SPEC.md) | What this is, the data model, acceptance criteria |
| [wiki/index.md](wiki/index.md) | Everything in the wiki, by type |

## Open the dashboard

Double-click `index.html`. Views: **Overview** (KPIs, the next 30 days, open actions, recent changes), **Projects** (in flight, pipeline, closed), **Roadmap** (timeline, with the people on each project on the rows beneath it), **Team** (engaged, starting soon, available, interested) and **Meetings**.

**To see it with data before anything is ingested, open `demo/index.html`.** It uses a fictional sample wiki in `demo/wiki/` (made-up people, clients and projects). See [demo/README.md](demo/README.md).

Or serve it locally: `python -m http.server 8765` and open http://localhost:8765.

## Everyday use

Start from fresh `main` on a new branch (see [CONTRIBUTING.md](CONTRIBUTING.md)), open the repository in the Claude desktop app's Code tab, then ask, for example:

- **Ingest a meeting:** "Ingest this transcript following AGENTS.md" and paste it, or point to `raw-sources/meetings/<file>`. The agent asks checkpoint questions, proposes the changes, and waits for your approval.
- **Log a new idea or prospect:** "Create a prospective project for <idea>, lab lead <name>, first conversation on <date>."
- **Update the roadmap:** "Move the prototype demo on <project> to 6 Feb and roll <person> off on 30 Jan."
- **Add someone to the team sheet:** "Add <name>, <discipline>, interested in joining the lab."
- **Ask questions:** "Who is free from February?", "What did we decide about <project>?", "Which prospects have no next step?"
- **Make an output:** "Write a one-page portfolio brief for the leadership call into outputs/."

After any change the agent runs `python dashboard/build.py`, which validates the wiki and regenerates the index and dashboard data. Then review the diff, commit, push and open a PR.

## Privacy

Raw transcripts stay on your laptop: `raw-sources/` is git-ignored, and CI fails if anything there is committed. No performance reviews, health, personal or compensation details go anywhere in this repository. See [AGENTS.md section 3](AGENTS.md#3-confidentiality-and-data-rules).
