---
name: lab-wiki-weekly-prune
owner: lab-leads
version: "1.0"
last_reviewed: 2026-12-17
scope: project
---

# Lab wiki — weekly full prune

## One job

Sweep the entire `wiki/` for data-quality defects that accumulate across many
small daily edits (`lab-standup-ingest` and manual ingests alike) and that a
per-page daily check can't see: duplicates, staleness, broken cross-links, orphans.
This skill never deletes or rewrites content on its own judgement of *what's
true* — only structural/hygiene issues. Anything that looks like a content
decision (e.g. "this project looks dead, should it be `discontinued`?") goes to
the digest as a question, never as an automated edit.

## When this runs

Weekly, scheduled (suggested: Monday morning, ahead of the first stand-up of the
week). Can also be run manually: "run the weekly wiki prune."

**Never use this for:** anything same-day / reactive — that's `lab-standup-ingest`'s
light daily check. This skill is deliberately the slower, broader pass.

## Procedure

### 1. Structural checks (run `python dashboard/build.py`, read full output)
- Any **error** → fix only if mechanical (e.g. a malformed frontmatter field whose
  correct value is unambiguous from the page's own content); otherwise digest it,
  do not guess at a fix.
- Collect every **warning**, not just new ones — this is the one place a full,
  unfiltered list belongs, since it's weekly not daily.

### 2. Duplicate / naming check
- Search for near-duplicate slugs or titles across `wiki/projects/`, `wiki/people/`,
  `wiki/clients/` (e.g. two pages that are plausibly the same project under
  different names). Do not merge automatically — list candidate duplicates in the
  digest with both slugs, for a lead to confirm.
- Check every page's `aliases` list for the client/project/person names used
  elsewhere in the wiki that aren't yet captured — propose additions in the
  digest, don't add them unasked (aliases affect matching in `lab-standup-ingest`,
  so getting them wrong has a knock-on effect; a lead should confirm).

### 3. Broken link / orphan check
- Every `[[wikilink]]` across all pages resolves to an existing slug. List any that
  don't.
- Every page under `wiki/projects/`, `wiki/people/`, `wiki/clients/`, `wiki/meetings/`,
  `wiki/topics/` is reachable from `wiki/index.md`. List any orphan.

### 4. Staleness check (flag only, never change status)
- A project page with `status: active` that no meeting or log entry has touched in
  30+ days → digest line, "no activity recorded in N days — still active?"
- A person page with `lab_status: member` whose only project assignments are all
  `completed`/`discontinued` → digest line, "no current assignment — alumni?"
- Never change `status` or `lab_status` here — flag only; AGENTS.md section 4
  reserves status changes for a sourced decision (section 5.6), which this skill
  has no new source for.

### 5. Report, don't fix silently
- Open a PR only if step 1 found a mechanical fix worth committing (e.g. a
  frontmatter typo). If the sweep found nothing to *write*, there is no PR — the
  digest-only findings (duplicates, staleness, orphans, missing aliases) go
  straight to a push notification, no commit needed for those.
- If a PR is opened (mechanical fixes only), it does **not** auto-merge — unlike
  `lab-standup-ingest`, a cross-wiki edit touching multiple pages at once is more
  consequential and gets a lead's look before merging, even though the
  per-meeting daily skill doesn't need one.

## Notification discipline
Always sends a notification if there is anything to report (duplicates found,
staleness flags, broken links, orphans) — weekly cadence means this is expected
to be read, unlike the daily skill's "silence by default." If the sweep is
genuinely clean, a short notification saying so is fine here (weekly, not daily —
the noise budget is different).

## Self-check
- [ ] Did I only flag, never silently fix, anything that's a content/status
      judgement rather than a structural defect?
- [ ] Did I check `aliases` and duplicates, not just links?
- [ ] Is every digest line specific enough to act on (names the slug, not just
      "a project")?

## Anti-patterns
- Never auto-merge a prune PR, even a trivial-looking one.
- Never change a project's `status` or a person's `lab_status` from this skill.
- Never merge two pages' content automatically because their titles look similar.
