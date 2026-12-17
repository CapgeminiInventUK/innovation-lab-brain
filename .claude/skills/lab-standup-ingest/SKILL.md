---
name: lab-standup-ingest
owner: lab-leads
version: "1.0"
last_reviewed: 2026-12-17
scope: project
---

# Lab Stand Up — automated daily ingest

## One job

Ingest today's "Lab Stand Up" AI facilitator recap from Microsoft Teams and update
`wiki/` with it, per AGENTS.md — **without** the lead checkpoint AGENTS.md section 6
normally requires. This skill's gates (below) stand in for that checkpoint. It does
nothing else: it does not ingest any other meeting, and it does not decide strategy,
only transcribe and file what the recap already says.

This is an explicit, scoped exception to AGENTS.md section 6, authorised by a lab
lead on 2026-12-17. See the "AGENTS.md exception" note at the end of this file —
keep that note in sync with AGENTS.md itself.

## When this runs

Triggered by a daily scheduled task, shortly after the stand-up ends (facilitator
recap typically posts ~10:57 for a 10:30 meeting). Can also be run manually for a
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
- Read the meeting chat (`teams_list_chats` / `chat_message_search`) for the message
  from `Facilitator@teams.microsoft.com` ("Everyone—that's a wrap...").
- If no facilitator recap exists 90 minutes after the meeting's scheduled end, send
  a push notification ("today's stand-up has no AI facilitator recap yet — check
  whether notes were taken manually") and stop. Do not fall back to the raw
  transcript to reconstruct a recap — that is a materially bigger inference step
  than this skill is scoped for.

### 2. Parse the recap
Extract its four standard sections as structured data:
- **Decisions** (list, each usually "Name: action")
- **Open question(s)**
- **Meeting notes** (sub-headed by topic, each a list of attributed statements)
- **Follow-up tasks** (task / assigned to / due date / bucket table)

Do not parse the **Agenda** checklist section — it is forward-looking planning, not
something to file.

### 3. Confidentiality / data gate — apply to every line, before any write
Run every extracted statement through `references/confidentiality-gate.md`. This
step is the lead-review stand-in; it is not optional and not summarisable — walk
every bullet.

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
  type `meeting`, `source: teams-ai-facilitator-recap` (not a raw-sources path —
  there is no saved transcript for this flow), `ingested_by: lab-standup-ingest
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
recap existed 90 minutes post-meeting. A clean day produces no notification at all.
Never send a "ran successfully, nothing to report" ping.

## AGENTS.md exception this skill relies on

AGENTS.md section 6 (lead checkpoint before writing) and section 9.4 (PRs merge only
when a lead asks) both carry an explicit, narrow carve-out for this skill only,
added 2026-12-17. If that carve-out is ever removed from AGENTS.md, this skill must
stop auto-merging and fall back to opening a PR for manual review — check AGENTS.md
is still in sync before relying on this file alone.

## Self-check before declaring a run done

- [ ] Did I check every recap line against the confidentiality gate, not just skim
      for obvious ones?
- [ ] Did I run `dashboard/build.py` and actually read its output, not assume it
      passed?
- [ ] Is every digest line specific enough that the lead can act on it without
      re-reading the recap themselves?
- [ ] Did I avoid inventing an owner, date, or decision the recap didn't state?

## Anti-patterns (never do these)

- Never treat silence on a line as "probably fine" — an unclassified statement is a
  **skip**, not a write.
- Never write a commercial figure "because it's only a rough number."
- Never resolve an EU-data/regulated-data mention as fact because "it's probably
  nothing" — it is always `Reported` + DPO flag, every time it appears.
- Never auto-merge if `dashboard/build.py` errored, regardless of how minor the
  edit looks.
- Never fall back to the raw transcript when the facilitator recap is missing —
  stop and notify instead.
