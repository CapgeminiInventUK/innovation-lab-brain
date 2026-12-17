---
type: project
title: "GRADE (NHS)"
status: active
stage: design-build
client: nhs
lab_lead:
start:
end: 2027-02-28
likelihood:
next_step: "Evidence-led validation: scripted technical tests, scoring and evidence checks"
next_date:
team:
  - person: chris
    role:
    allocation:
    from:
    to:
  - person: laison
    role:
    allocation:
    from:
    to:
  - person: serena
    role:
    allocation:
    from:
    to:
milestones:
  - date: 2026-11-02
    label: "Optimisation for an NHS use case reported (sprint review)"
  - date: 2026-11-24
    label: "Reported technically near testing"
tags: [client, health, reusable-asset]
aliases: ["GRADE / NHS", "INIT-003", "GRADE"]
sources: [2026-11-12-lab-evidence-pack, 2026-11-26-copilot-weekly-review, 2026-11-27-hmrc-ai-squad-call, 2026-12-04-ai-steerco-recap, 2026-12-14-lab-activity-impact-review]
updated: 2026-12-17
---

# GRADE (NHS)

## Summary

GRADE is an AI-driven assessment coach for GDS-style service assessment readiness, optimised for a specific NHS use case. On 2026-11-24 it was reported technically near testing, with evidence-led validation as the next focus rather than more features. The Activity and Impact Review calls it a working MVP with no confirmed client purchase.

## Scope and approach

- In scope (reported): an assessment coach that finds evidence gaps, asks targeted questions, recognises repetition, resumes sessions and gives prescriptive improvement guidance.
- Out of scope: not established.
- Lab method stage and what "done" looks like for this stage: validated scoring and evidence handling on realistic material, tested internally before real users.

## Team

Chris, Laison and Serena are working on GRADE (Massimo, 2026-12-17). Validation was named in the 24 Nov report against Chris and two colleagues.

## Actions

| Action | Owner | Due | Status | Source |
| --- | --- | --- | --- | --- |
| GRADE feature gap analysis and share timescales (ACT-007; may overlap validation) | not established | not established | open | [[2026-11-12-lab-evidence-pack]] |
| Begin GRADE validation: scripted tests, scoring and evidence checks, realistic assessment material, a previously failed NHS assessment as a test case (ACT-013) | Chris (named in report, with two colleagues) | not established | open | [[2026-11-26-copilot-weekly-review]] |

## Decisions

| Date | Decision | Source |
| --- | --- | --- |
| 2026-12-17 | Confirmed in flight (active); end date set to 2027-02-28 (from "end of February", Massimo 2026-12-17) | lead |

## Risks

| Risk | Impact | Owner | Mitigation | Status |
| --- | --- | --- | --- | --- |
| Needs substantial work to be robust enough for its purpose (RISK-003); robustness not independently assessed | not established | not established | evidence-led validation | open |
| IP and support ownership if reused beyond the NHS use case (RISK-016) | not established | not established | not established | open |

## Open questions

- **Proposed (Chris, 2026-12-04):** GRADE could be one of the lab's first differentiator products, used to help win government bid work. Not an approved direction; no bid evidenced.
- **Proposed:** combine GRADE testing with DWP AI-tools hackathons; a hackathon concept was shared.
- Where will realistic assessment material come from, and is it cleared for use?
- What validation criteria define success?

## Sources

- [[2026-11-12-lab-evidence-pack]]
- [[2026-11-26-copilot-weekly-review]]
- [[2026-11-27-hmrc-ai-squad-call]] (named as existing lab material)
- [[2026-12-04-ai-steerco-recap]]
- [[2026-12-14-lab-activity-impact-review]]
