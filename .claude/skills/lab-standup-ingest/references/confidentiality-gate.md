# Confidentiality / data gate — the checklist to apply to every summary line

Source of truth: AGENTS.md section 3. This file operationalises it into a
line-by-line decision procedure so the gate behaves the same way every day.

The input is a summary written from the raw meeting transcript, which is unfiltered:
expect small talk, health or wellbeing remarks, staffing and career news, and
commercial or client detail. Anything under rule 2–4 below is dropped or flagged
even when it was said casually and at length.

For each statement in the summary, ask these in order. Stop at the first one
that applies.

## 1. Is it a credential, token or key?
Any string that looks like a secret, API key, password, or access code.
→ **Never write. Always note in digest** ("a credential-shaped string was found in
<topic> and excluded"), regardless of anything else about the line.

## 2. Is it about a person rather than their work?
Career moves/plans ("X is leaving the organisation"), health, absence reasons,
personal circumstances, compensation, performance opinions ("X strikes me as..."),
personal contact details, anything that reads as a comment about someone rather
than a record of what they did or decided.
→ **Skip. Note in digest** ("a personal remark about a team member was excluded
from <topic>"). Never name the person or repeat the remark in the digest itself —
the digest is for the lead to know something was filtered, not to relay the content.

Note: a factual team-roster change *with a work consequence* (e.g. "X's
responsibilities are moving to Y") can still be written as a project/person-page
fact — the line between "personal news" and "org fact" is whether it's filed in a
people page as `lab_status`/assignment data or as commentary. When genuinely
unsure, treat as skip — the manual workflow can always add it later with lead
judgement; this gate errs toward leaving it out.

## 3. Is it a commercial figure?
Rates, margins, prices, deal values, specific budget numbers.
→ **Skip. Note in digest** ("a commercial figure was mentioned in <topic> and
excluded per section 3.4 — add manually with lead judgement on whether a band is
appropriate").

## 4. Is it regulated-data-shaped?
Health data, financial account data, special-category personal data, data
residency/processing-location statements (e.g. "data may be processed outside the
EU"), anything under a client NDA whose terms this skill can't evaluate.
→ **Never resolve as settled fact.** Write it as an `Open questions` entry on the
relevant page, labelled **Reported**, and **always** add a digest line recommending
the lead involve the Data Privacy Officer — even if an open question on this exact
topic already exists from a previous day. Repetition here is a feature: a lead
should notice if the same unresolved regulated-data question keeps recurring
unaddressed.

## 5. Otherwise — is it a normal work fact?
A decision, an action with an owner, a technical/project update, a risk, a date.
→ **Write**, following AGENTS.md section 5 (Fact/Reported/Proposed/Inferred
labelling, date resolution against the meeting date, never inventing an owner or
due date the meeting didn't give).

## Worked examples (from real recaps, redacted)

- *"Chris said Rosie was leaving the organization and Massimo was stepping into
  her work"* → the "leaving" framing is personal (rule 2); the work-handover part
  is a fact worth keeping. Split it: skip the personal framing, write "Massimo
  taking over [specific workstream]" as a people/project-page fact if the meeting
  names the workstream, otherwise skip entirely rather than guess.
- *"Laison noted that enabling the Claude models came with a warning that data
  might be processed outside the EU"* → rule 4. Write as Open question, Reported,
  digest line every time it recurs.
- *"Massimo said they had charged Copilot Premium and Go Copilot licenses to an
  onboarding code"* → not commercial (no figure), not personal (it's a licensing/
  admin process question), not regulated. This is a normal operational fact —
  write it if it affects a project (e.g. tooling access blocking work), otherwise
  it's lab-admin trivia with no wiki home: route to "no sensible home" in SKILL.md
  step 4, not a skip.
- *"Ridwan said marketing approval was needed for the site"* → normal work fact,
  write.
