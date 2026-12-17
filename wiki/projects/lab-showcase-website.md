---
type: project
title: "Lab showcase website"
status: active
stage: design-build
client:
lab_lead:
start: 2026-11-20
end:
likelihood:
next_step: "Share first-pass site at the Digital Factory call; style lab assets page; connect enquiry form to Microsoft Forms"
next_date:
team:
  - person: ridwan
    role:
    allocation:
    from:
    to:
  - person: chris
    role:
    allocation:
    from:
    to:
milestones:
  - date: 2026-11-20
    label: "Lab Showcase Site meeting: positioning and architecture agreed"
  - date: 2026-11-25
    label: "Intended publication date (not confirmed)"
tags: [internal, visibility]
aliases: ["Lab Showcase Site", "INIT-015"]
sources: [2026-11-26-copilot-weekly-review, 2026-12-17-lab-standup]
updated: 2026-12-17
---

# Lab showcase website

## Summary

A public-facing site for potential clients and internal stakeholders, leading with what the lab does, its value and examples of work. Setup was reported complete on 2026-11-24 with an intention to publish on 2026-11-25; publication is not independently confirmed.

Update 2026-12-17: first-pass styling done with gradients and a short story per case study; a set of 13 downloadable case studies and an upgraded IGNITE deck are ready for a lab assets page; the contact form currently opens a pre-filled email, with a Microsoft Forms funnel still wanted; Chris plans to show the site at the Digital Factory call the same day ([[2026-12-17-lab-standup]]).

## Scope and approach

- In scope (agreed 2026-11-20, reported): business outcomes first, with technical detail separate; standardised, sector-based case studies, anonymised where needed; a private Capgemini GitHub repository connected to Vercel; static HTML and JavaScript at first; an AI-assisted case-study workflow; get it live rather than over-refine.
- Out of scope: internal roadmaps and pipelines; a custom paid domain (deferred).
- Lab method stage and what "done" looks like for this stage: live site with approved case studies.

## Team

Ridwan and Chris are building the lab site (Massimo, 2026-12-17).

## Actions

| Action | Owner | Due | Status | Source |
| --- | --- | --- | --- | --- |
| Publish the lab website (ACT-009) | not established (the builder) | 2026-11-25 | open | [[2026-11-26-copilot-weekly-review]] |
| Provide case studies, an enquiry form or link and optional lab email (ACT-010) | Chris (named in report, with two colleagues) | not established | open | [[2026-11-26-copilot-weekly-review]] |
| Present the website build method at an AI & Digital Factory call after launch (ACT-018) | Chris (named in report, with a colleague) | not established | open | [[2026-11-26-copilot-weekly-review]] |
| Thought leadership article: building your application for agentic use (agents already pointed at government forms; the lab should have a view on what it takes) | Chris, Massimo | 2027-01-31 (from "end of January", set 2026-12-17) | open | lead note, 2026-12-17 |
| Build a lab MCP server (none exists), so a Copilot agent can interact with the website and services; extend later with IGNITE, agentic SDLC and Forward Deployed Innovation content | Chris, Massimo | 2027-01-31 (from "end of January", set 2026-12-17) | open | lead note, 2026-12-17 |

## Decisions

| Date | Decision | Source |
| --- | --- | --- |
| 2026-12-17 | Start date set to 2026-11-20, the Lab Showcase Site meeting where positioning and architecture were agreed, so Ridwan and Chris show as engaged; end not established | [[2026-11-26-copilot-weekly-review]] |
| 2026-11-20 | Architecture: private Capgemini GitHub repository connected to Vercel, static site (reported agreement) | [[2026-11-26-copilot-weekly-review]] |

## Actions (stand-up, 2026-12-17)

| Action | Owner | Due | Status | Source |
| --- | --- | --- | --- | --- |
| Send brand guidelines (markdown) to Chris | Ridwan | not established | open | [[2026-12-17-lab-standup]] |
| Style the lab assets page | Chris | not established | open | [[2026-12-17-lab-standup]] |
| Share the site at the Digital Factory call | Chris | 2026-12-17 (from "later") | open | [[2026-12-17-lab-standup]] |

## Risks

| Risk | Impact | Owner | Mitigation | Status |
| --- | --- | --- | --- | --- |
| Depends on approved, anonymised case studies and a content workflow (RISK-013) | launch content | not established | not established | open |

## Open questions

- Is the site live, and at what address?
- Who approves the anonymised case studies? Apply the National Gas attribution restriction.
- **Proposed, outside the agreed architecture:** a database service feeding case-study content.
- **Proposed:** the MCP server may be its own project once scoped; where it is hosted and what it exposes first are not established.
- Is this the same item as INIT-012 "Lab showcase platform"? Not established.

## Sources

- [[2026-11-26-copilot-weekly-review]]
- [[2026-12-17-lab-standup]]
