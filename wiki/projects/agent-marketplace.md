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
next_step: "Initial login and analytics version, then testing"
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
sources: [2026-11-12-lab-evidence-pack, 2026-11-26-copilot-weekly-review, 2026-12-14-lab-activity-impact-review]
updated: 2026-12-17
---

# Agent Marketplace

## Summary

A lab-built repository of agents. Login and analytics work resumed on 2026-11-23 to 25, including a reusable organisational authentication pattern for internal lab applications, with an initial version targeted before Christmas (reported). The Activity and Impact Review reports a BT-wide trial. "Agent Library" and "Agent Marketplace" are treated as one item.

## Scope and approach

- In scope: centralised sign-on, usage analytics, a reusable authentication pattern.
- Out of scope: not established.
- Lab method stage and what "done" looks like for this stage: initial version, tested with feedback.

## Team

Laison is working on the Agent Library (Massimo, 2026-12-17). The 23 to 25 Nov report says an engineer resumed the work.

## Actions

| Action | Owner | Due | Status | Source |
| --- | --- | --- | --- | --- |
| Develop centralised sign-on and analytics (ACT-008); target before Christmas | Chris (named in report, with an engineer) | 2026-12-24 (from "before Christmas", report 2026-11-26) | open | [[2026-11-26-copilot-weekly-review]] |
| Consult Group Security on an approved Capgemini and Azure-backed login route | Chris | not established | open | [[2026-11-26-copilot-weekly-review]] |

## Decisions

| Date | Decision | Source |
| --- | --- | --- |
| 2026-12-17 | Confirmed in flight (active); end date set to 2027-02-28 (from "end of February", Massimo 2026-12-17) | lead |

## Risks

| Risk | Impact | Owner | Mitigation | Status |
| --- | --- | --- | --- | --- |
| Login depends on a Group Security approved route (RISK-010) | release | Chris | consult Group Security | open |

## Open questions

- Is Agent Library the same item as Agent Marketplace? Treated as one until confirmed.
- Scope and results of the BT-wide trial. Not established.

## Sources

- [[2026-11-12-lab-evidence-pack]]
- [[2026-11-26-copilot-weekly-review]]
- [[2026-12-14-lab-activity-impact-review]]
