---
name: lab-standup-ingest
owner: lab-leads
version: "1.1"
last_reviewed: 2026-12-17
scope: project
---

# Lab Stand Up — automated daily ingest

## One job

Ingest today's "Lab Stand Up" meeting from Microsoft Teams and update `wiki/` with
it, per AGENTS.md — **without** the lead checkpoint AGENTS.md section 6 normally
requires. This skill's gates (below) stand in for that checkpoint. It does nothing
else: it does not ingest any other meeting, and it does not decide strategy, only
transcribe and file what the meeting actually said.

**Source: the Teams meeting transcript.** The AI facilitator's recap is *not* used:
it is posted as a Loop file (`.loop`) in the organiser's OneDrive, which the
Microsoft 365 connector cannot read (checked 2026-12-17: `read_resource` refuses
`.loop` as text and as a raw file). The transcript is readable, complete, and is the
primary record of the meeting, so it is treated as the **Fact** source (lead
decision, 2026-12-17). The skill writes its own structured summary from it.

This is an explicit, scoped exception to AGENTS.md section 6, authorised by a lab
lead on 2026-12-17. See the "AGENTS.md exception" note at the end of this file —
keep that note in sync with AGENTS.md itself.

## When this runs

Triggered by a daily scheduled task, shortly after the stand-up ends (the transcript
is normally available within minutes of the meeting ending, ~11:05 for a 10:30
meeting). Can also be run manually for a
backfill, e.g. "run lab-standup-ingest for 2026-12-16".

**Never use this skill for:** any other meeting (client calls, sprint reviews, 1:1s,
scoping sessions). Those still go through the manual AGENTS.md section 6 flow with a
lead checkpoint — this skill's gates are tuned for the stand-up's low-stakes, internal,
recurring nature and are not a substitute for lead review on client-facing material.

## Procedure (fixed order — do not reorder or skip a step)

### 1. Locate today's occurrence
- Find today's "Lab Stand Up" calendar occurrence (Microsoft 365 connector,
  `outlook_calendar_search` on the series, organiser rosie.kelly@capgemini.com).
- If no occurrence exists today (cancelled, holiday), stop silently. No notification —
  an absent meeting is not a failure.
- `read_resource` the event (URI from the search result) and take its
  `meetingTranscriptUrl` field. Read that URI verbatim with `read_resource` and
  `brief: true`. For a recurring series it returns the most recent transcripts:
  use the one whose `createdDateTime` falls on today's occurrence (the response
  lists transcripts with their dates; ignore the series-level `startDateTime`,
  which is not the occurrence date). Scope with `?start=…&end=…` if needed.
- If no transcript exists 90 minutes after the meeting's scheduled end (transcription
  off, or not started), send a push notification ("today's stand-up has no transcript
  — check whether notes were taken manually") and stop. Do not substitute the
  facilitator recap Loop file (unreadable) or chat fragments.
- Do not read the facilitator's chat messages: they are links to the unreadable Loop
  file and carry no content.

### 2. Summarise the transcript
Produce the same four sections as structured data, from the transcript only:
- **Decisions** (each "Name: action"; only what was actually agreed)
- **Open question(s)** (raised and left unresolved)
- **Meeting notes** (sub-headed by topic, each a list of attributed statements —
  work content only; drop greetings, banter and tangents)
- **Follow-up tasks** (task / assigned to / due date / bucket; owner and due date
  only if stated in the meeting — otherwise `not established`)

Rules for summarising:
- Attribute by the speaker name in the transcript. Transcription is imperfect: if a
  name, product or number looks garbled (e.g. a term that makes no sense in context),
  do not guess — write it as heard with `(transcript unclear)` or leave it out.
- Resolve relative dates against the meeting date, per AGENTS.md section 5.4.
- Keep it succinct: record decisions, actions, owners, dates, risks and updates, not
  a retelling. Quotes at most one sentence (AGENTS.md section 3.2).
- Labelling: a statement of something decided or done, as stated in the transcript,
  is a **Fact**; a suggestion is **Proposed**; something said about a third party or
  an expectation is **Reported**. Same rules as any manual ingest of a transcript.
- The meeting page's `source:` is `teams-meeting-transcript`; the transcript text
  itself is not saved to the repo.

### 3. Confidentiality / data gate — apply to every line, before any write
Run every extracted statement through `references/confidentiality-gate.md`. This
step is the lead-review stand-in; it is not optional and not summarisable — walk
every bullet. The transcript is unfiltered (it includes personal chat, staffing
remarks and commercial talk that a recap would have dropped), so the gate matters
more here: apply it to the transcript while summarising, and again to the finished
summary before any write.

Each statement resolves to one of:
- **Write** — a normal work fact (decision, action, project/technical update).
- **Skip, note in digest** — content AGENTS.md section 3 excludes (personal/HR/
  health/comp/personal-contact content, an opinion about a person, a commercial
  figure). Leave it out of the wiki entirely. Record one line for the day's
  notification digest: what kind of thing was skipped and from which topic heading,
  never the content itself.
- **Flag, write as an Open question, note in digest** — anything regulated-data-shaped
  (health, financial account data, special-category personal data, data-residency/
  processing-location questions, NDA-uncertain client data). Write it as an
  `Open questions` entry labelled **Reported**, never as a resolved fact, and add a
  line to the digest recommending the lead loop in the Data Privacy Officer.
- **Credentials/tokens/keys** — never write, always note in digest regardless of
  surrounding content.

### 4. Match to wiki pages
For each decision/action/note, search `wiki/index.md` and `dashboard/brain.json`
(slugs, titles, aliases) for the project/person/client it concerns.
- **Single clear match** → update that page (team assignments, dates, decisions,
  actions, risks — standard columns, section 4/5 rules on Fact/Reported/Proposed/
  Inferred labelling and date resolution apply exactly as in the manual workflow).
- **No match, but clearly a new project/person/client** → create the page from the
  matching template. Add one digest line: "created `[[slug]]` — <one-line reason>."
  Creating a page is the one write this skill always surfaces, even on an otherwise
  clean run, because a lead should know a new entity exists.
- **Ambiguous (could be two pages) or no sensible home** → do not guess. Write the
  item into the day's meeting page only, under its own `## Unmatched items` section,
  and add a digest line. Never silently drop a work fact because it didn't match.

### 5. Write
- Always create today's meeting page (`wiki/meetings/YYYY-MM-DD-lab-standup.md`),
  type `meeting`, `source: teams-meeting-transcript` (not a raw-sources path —
  the transcript is read live from Teams and not saved for this flow), `ingested_by: lab-standup-ingest
  (automated)`.
- Apply the matched updates to project/person/client pages.
- Append `wiki/log.md`: `## [YYYY-MM-DD] ingest | Lab Stand Up | by automation`,
  listing pages touched, one `Note:` line.

### 6. Build check — the one hard gate
Run `python dashboard/build.py`.
- **Any error** → abort. Discard the working tree changes (nothing committed, nothing
  pushed). Send a push notification with the build's error output. This is the only
  condition that blocks the whole day's update, including the parts that would
  otherwise have been clean.
- **Warnings** → do not block. Pass through silently unless a warning's text matches
  the confidentiality-gate patterns (e.g. a flagged `not established` on something
  that should have been filled from a Decisions line) — in that case add one digest
  line, same as any other flag.

### 7. Touched-pages prune (daily, light)
Run `references/confidentiality-gate.md`'s companion check, `prune-light.md` logic,
against only the pages touched in step 5: broken `[[wikilinks]]`, a status change
with no `## Decisions` source line, a page no longer reachable from `wiki/index.md`.
Fix what's mechanical (re-run the build); add anything needing judgement to the
digest. The full-wiki sweep is a separate skill (`lab-wiki-weekly-prune`) — do not
run it here.

### 8. Commit, PR, merge
- Branch `ingest/YYYY-MM-DD-lab-standup` from latest `main`.
- Commit (`ingest: YYYY-MM-DD Lab Stand Up`), push, open a PR. PR body: pages
  touched/created, and the full digest from steps 3/4/6/7 (even if empty — say
  "No items flagged").
- **If step 6 passed with no new-page creation and an empty digest from steps 3/4/7:
  auto-merge immediately.** This is the fully silent, "nothing to see" path.
- **If the digest has any content (a skip, a flag, a new page, an unmatched item) but
  step 6 passed:** still auto-merge (per lead decision: digest items don't block
  merge, they just need eyes) — but send the push notification with the digest.
  Never let a digest item sit unmerged *and* unnotified.
- **If step 6 failed:** nothing merges, nothing is even left as an open PR (see
  step 6) — just the notification.

### 9. Notification discipline
Push notification (not email — a daily email for a non-event trains the lead to
ignore it) fires **only** when: the build failed, the digest is non-empty, or no
transcript existed 90 minutes post-meeting. A clean day produces no notification at all.
Never send a "ran successfully, nothing to report" ping.

## AGENTS.md exception this skill relies on

AGENTS.md section 6 (lead checkpoint before writing) and section 9.4 (PRs merge only
when a lead asks) both carry an explicit, narrow carve-out for this skill only,
added 2026-12-17. If that carve-out is ever removed from AGENTS.md, this skill must
stop auto-merging and fall back to opening a PR for manual review — check AGENTS.md
is still in sync before relying on this file alone.

## Self-check before declaring a run done

- [ ] Did I check every summary line against the confidentiality gate, not just skim
      for obvious ones — and did personal chat or staffing remarks stay out?
- [ ] Did I run `dashboard/build.py` and actually read its output, not assume it
      passed?
- [ ] Is every digest line specific enough that the lead can act on it without
      re-reading the transcript themselves?
- [ ] Did I avoid inventing an owner, date, or decision the transcript didn't state,
      and flag garbled transcription instead of guessing?

## Anti-patterns (never do these)

- Never treat silence on a line as "probably fine" — an unclassified statement is a
  **skip**, not a write.
- Never write a line you could only support by guessing at a mis-transcribed word.
- Never write a commercial figure "because it's only a rough number."
- Never resolve an EU-data/regulated-data mention as fact because "it's probably
  nothing" — it is always `Reported` + DPO flag, every time it appears.
- Never auto-merge if `dashboard/build.py` errored, regardless of how minor the
  edit looks.
- Never copy transcript passages into the wiki beyond a one-sentence quote, and never
  commit the transcript.
- Never use this transcript flow for any other meeting.
