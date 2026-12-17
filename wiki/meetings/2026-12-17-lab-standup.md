---
type: meeting
title: "Lab Stand Up, 2026-12-17"
date: 2026-12-17
attendees: [massimo-feliciello, laison, chris, ridwan]
projects: [agent-marketplace, lab-showcase-website, lab-second-brain]
source: teams-meeting-transcript
ingested_by: lab-standup-ingest (automated)
updated: 2026-12-17
---

# Lab Stand Up, 2026-12-17

## Lead's takeaway

Not applicable: automated ingest of the Teams transcript, no lead checkpoint (AGENTS.md section 6 exception). Also present: Rosie Kelly and Micheal Osei (EDA product team, joined to catch up). Statements below are **Fact** (as stated in the meeting) unless labelled.

## Summary

**Agent Library (Laison)**
- Login screen moved to "in review", effectively done; final security checks run with an agent-based security review that suggested fixes, which were applied.
- Sign-in reuses the AI Fluency credentials, with Google, Apple, Microsoft and local sign-in as in AI Fluency. Users without an account are redirected to AI Fluency to register. The project is broadcast within BT.
- **Proposed:** disable the native first-time password protection now that the login is in place ("I might not need that anymore").
- Milestone plan (Laison): 1) login, done; 2) profiling and role-based access control, in progress, inheriting AI Fluency roles (admin, super user, approver, normal user), with new sidebar and profile screens; 3) per-user usage analytics (who creates which agents, what they open); 4) governance: an approval route for uploading agents. Today anyone can upload.
- **Proposed:** approval via a simple submission reviewed by approvers, with a Power Platform workflow notifying in Teams, like AI Fluency; more steps later if needed.
- Next piece in progress: claiming existing agents. Authors are mapped to company email addresses (a small migration). Owners can edit only their own agents.
- Also working on a WebEx deployment (transcript unclear), not needed before Laison's return, with feature requests expected from a colleague called George (transcript unclear).
- Tip: create GitHub issues with just a title, then have an AI coding agent fill the detail, sub-issues and milestones, so progress stays tracked in the repository.

**Lab ways of working (Chris, Massimo)**
- The lab moved from a Planner/Kanban view to project-level GitHub issues boards, working "in code" with Claude and the second brain and using agents more.
- Chris asked that AI-generated tickets and documents be as succinct as possible, with a three-line summary at the top and detail below, to keep human oversight practical. Massimo: probably one for the new year, may feed into the brain. Laison: can be added as a project-level instruction.
- Massimo has not yet set up the pull-through of the issues board; plan is today or tomorrow.

**Lab showcase site and collateral (Ridwan, Chris)**
- Ridwan is sending the brand guidelines (converting them to markdown saves tokens, and they can also drive slide decks) and has shared the thumbnail artwork assets. This week he starts the admin pieces for customer management (as said).
- Chris upgraded the IGNITE deck (workshops plus delivery framework, two-week ideal, every engagement ends in a decision) and built a downloadable set of 13 case studies in a shared format (challenge, approach, value). All AI-generated, to be improved.
- First pass of the site styling is done: gradients applied, the decorative star nodes removed, each case study links to a short story. Contact form currently opens a pre-filled email, not the Microsoft Forms funnel (still wanted). A "lab assets" page (case studies, IGNITE, tokenomics site and agent-delivery economics document) is not yet styled. Chris plans to share the site at the Digital Factory call later today. Release one is the target.

**Opportunities and partners (Chris)**
- **Reported:** a contact in the secure-space business was shown the lab's work and has passed it on; keen on how the lab works and its commercial model. Chris sees National Gas as a reference for the "warm idea, work together, bring resources in if it converts" model. Related to an earlier hackathon on tracking data without it being hackable.
- **Proposed:** a conversation between the lab and EDA on collaboration and bringing in EDA people when needed. Micheal (EDA product team) agreed.
- **Reported:** a hosted engagement platform (SEMs) appears to meet a Home Office bid requirement; Chris has a meeting later today. See Unmatched items.

## Decisions

| Date | Decision | Source |
| --- | --- | --- |
| 2026-12-17 | Agent Library login screen moved to in review (done pending final checks) | this meeting |
| 2026-12-17 | Agent Library reuses AI Fluency sign-in and roles | this meeting |

## Actions

| Action | Owner | Due | Status | Source |
| --- | --- | --- | --- | --- |
| Finish profiling and role-based access control; then claim existing agents by email | Laison | not established | open | this meeting |
| Send the waiting-room (approval process) spec to the person who proposed the idea ("Donald", transcript unclear) for review, then to Laison; include the four roles | Rosie | 2026-12-17 (from "today") | open | this meeting |
| Post an end-of-day status update, with everything committed and pushed | Laison | 2026-12-17 (from "end of the day") | open | this meeting |
| Send brand guidelines to Chris | Ridwan | not established | open | this meeting |
| Start customer-management admin pieces | Ridwan | week of 2026-12-14 (from "this week") | open | this meeting |
| Show first-pass site styling and share the site at the Digital Factory call | Chris | 2026-12-17 (from "later") | open | this meeting |
| Style the lab assets page | Chris | not established | open | this meeting |
| Set up pull-through of the GitHub issues board into the brain | Massimo | 2026-12-18 (from "today or tomorrow", meeting 2026-12-17) | open | this meeting |
| Add a succinct three-line-summary format to project instructions for AI-written issues | not established | not established | open | this meeting |

## Risks

| Risk | Impact | Owner | Mitigation | Status |
| --- | --- | --- | --- | --- |
| Per-user usage tracking and author-to-email mapping involve personal data (inferred, not raised in the meeting) | privacy | not established | Consult the Data Privacy Officer before analytics go live | open |

## Dates mentioned

| Date | What | As said |
| --- | --- | --- |
| 2026-12-17 | Rosie's spec to reviewer; Chris's Digital Factory call and partner meeting | "today", "later" |
| 2026-12-18 | Issues board pull-through | "today or tomorrow" |

## Open questions

- Who approves agent uploads, and what are the approval criteria? Proposed route only (Laison).
- **Reported (regulated-data shaped):** for a hosted SaaS platform discussed in the context of a Scottish Water build, maintenance was said likely to move to India. Hosting location, data access and handoff are not established. Recommend the lead involve the Data Privacy Officer.
- **Reported (personal data):** usage tracking per user in the Agent Library: what is collected and retention are not established. Recommend the Data Privacy Officer.

## Unmatched items

- Home Office bid: Chris reported a hosted engagement platform (SEMs) meets its stated requirement for a hosted platform with client login and report collection, and a meeting is planned later today. No matching wiki page.
- Secure-space opportunity and EDA collaboration (above): no matching project or client page.
- Cadent group chat: Rosie said she would add Massimo to a chat for the "Caden" work (transcript unclear, probably Cadent; see [[cadent-regulatory-reporting]]). Florian, setting up lab work, was given Massimo's name for lab ways of working.

## Left out

Personal remarks and staffing/career news about team members, a health or wellbeing remark, an off-topic anecdote including a money figure. Details in the run digest.
