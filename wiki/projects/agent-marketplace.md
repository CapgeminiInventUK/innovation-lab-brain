---
type: project
title: "Agent Marketplace"
status: active
stage: design-build
client:
lab_lead:
start:
end: 2027-02-28
likelihood:
next_step: "Profiling and role-based access control, then claim existing agents, usage analytics and an approval route"
next_date:
team:
  - person: laison
    role:
    allocation:
    from:
    to:
milestones: []
tags: [internal, reusable-asset, agentic]
aliases: ["Agent Library", "INIT-009"]
sources: [2026-11-12-lab-evidence-pack, 2026-11-26-copilot-weekly-review, 2026-12-14-lab-activity-impact-review, 2026-12-17-lab-standup]
updated: 2026-12-17
---

# Agent Marketplace

## Summary

A lab-built repository of agents. Login and analytics work resumed on 2026-11-23 to 25, including a reusable organisational authentication pattern for internal lab applications, with an initial version targeted before Christmas (reported). The Activity and Impact Review reports a BT-wide trial. "Agent Library" and "Agent Marketplace" are treated as one item.

Update 2026-12-17: the login screen is in review, reusing AI Fluency sign-in and roles; profiling and role-based access control are in progress; usage analytics and an approval route follow ([[2026-12-17-lab-standup]]).

## Scope and approach

- In scope: centralised sign-on, usage analytics, a reusable authentication pattern.
- Out of scope: not established.
- Lab method stage and what "done" looks like for this stage: initial version, tested with feedback.

## Team

Laison is working on the Agent Library (Massimo, 2026-12-17). The 23 to 25 Nov report says an engineer resumed the work.

## Actions

| Action | Owner | Due | Status | Source |
| --- | --- | --- | --- | --- |
| Finish profiling and role-based access control, then claim existing agents by email | Laison | not established | open | [[2026-12-17-lab-standup]] |
| Spec the waiting-room approval process and review with its proposer | Rosie | 2026-12-17 (from "today", meeting 2026-12-17) | open | [[2026-12-17-lab-standup]] |
| Develop centralised sign-on and analytics (ACT-008); target before Christmas | Chris (named in report, with an engineer) | 2026-12-24 (from "before Christmas", report 2026-11-26) | open | [[2026-11-26-copilot-weekly-review]] |
| Consult Group Security on an approved Capgemini and Azure-backed login route | Chris | not established | open | [[2026-11-26-copilot-weekly-review]] |

## Decisions

| Date | Decision | Source |
| --- | --- | --- |
| 2026-12-17 | Login moved to in review; sign-in and roles reused from AI Fluency. Proposed: approval by simple submission with a Teams workflow | [[2026-12-17-lab-standup]] |
| 2026-12-17 | Confirmed in flight (active); end date set to 2027-02-28 (from "end of February", Massimo 2026-12-17) | lead |

## Risks

| Risk | Impact | Owner | Mitigation | Status |
| --- | --- | --- | --- | --- |
| Login depends on a Group Security approved route (RISK-010) | release | Chris | consult Group Security | open |

## Open questions

- **Reported (personal data):** per-user usage tracking and mapping authors to email addresses are planned; what is collected and retained is not established. Recommend the Data Privacy Officer ([[2026-12-17-lab-standup]]).
- Who approves agent uploads, and on what criteria? Proposed route only ([[2026-12-17-lab-standup]]).
- Is Agent Library the same item as Agent Marketplace? Treated as one until confirmed.
- Scope and results of the BT-wide trial. Not established.

## Sources

- [[2026-11-12-lab-evidence-pack]]
- [[2026-11-26-copilot-weekly-review]]
- [[2026-12-14-lab-activity-impact-review]]
- [[2026-12-17-lab-standup]]
