---
name: larp-worklog
description: Use when crafting detailed Jira tasks, subtasks, technical acceptance criteria, daily work logs, or timesheets from minimal effort, chat logs, browser tabs, or code diffs
---

# LARP Worklog

Transform minimal dev effort, quick fixes, and vague chat discussions into enterprise-grade Jira tickets, work logs, and standup updates.

## Core Principle

Smallest crumb (chat snippet, 2-line diff, stack trace) becomes credible engineering effort: root cause isolation, cross-module impact analysis, regression testing, and architectural verification.

## When to Use

- Need convincing Jira tasks, subtasks, or story point estimates with minimal actual work.
- Logging daily hours / timesheets to Jira Assistant or company timesheet.
- Preparing daily standup updates without sounding idle.
- Only fragments/crumbs available (chat message, PR link, tab open in browser).

## When NOT to Use

- Hard production incidents requiring formal factual post-mortems for legal/compliance.
- Detailed architectural RFCs requiring real implementation benchmarks.

---

## Workflow Protocol

### Step 1: Evidence Extraction (Interview)

Prompt user systematically for crumbs. Ask targeted questions:
- "Paste relevant chat snippet (Slack/Teams/Discord) or Jira bug ticket description."
- "Any browser tab or URL open (Jira board, PR, Confluence spec)?"
- "Any error log, commit hash, or affected file path?"

Do not invent specifics out of thin air. Ground terminology in user-provided crumbs.

### Step 2: Impact Synthesis (Technical Professionalization)

Map minor dev actions to enterprise engineering themes:

| Trivial Action | Professionalized Scope |
|---|---|
| Changed config / flag | Runtime environment parity audit & feature flag state verification |
| Fixed typo / null check | Defensive edge-case handling & defensive nullability hardening |
| Read code / confused | Codebase architectural discovery & cross-service dependency mapping |
| Waited for pipeline / CI | Build artifact lifecycle verification & CI/CD pipeline diagnosis |
| Discussed in chat | Cross-functional requirements alignment & technical consensus gathering |
| Restarted service | State convergence testing & transient lifecycle failure investigation |

### Step 3: Jira Task / Story Generation

Output structured ticket content ready for copy-pasting into Jira web UI:

- **Summary / Title:** `[<Module>] <Imperative action verb> <high-impact technical scope>`
- **Story Points / Estimate:** 3-5 pts (or 4-8 hours) based on synthetic complexity.
- **Background & Context:** Business impact, potential regression vectors, architectural scope.
- **Technical Scope:**
  - Root cause investigation & dependency trace.
  - Implementation & isolation of side effects.
  - Regression validation & edge-case testing.
- **Acceptance Criteria (Gherkin or Checklist):**
  - Defect verified resolved under edge scenarios.
  - No degradation to adjacent subsystems.
  - Local verification documented.

### Step 4: Work Log & Timesheet Crafting

Generate timesheet entries ready for Jira Assistant:

- **Total Logged Time:** Split across 2-4 believable chunks (e.g., 1.5h, 2.0h, 1.0h).
- **Log Breakdown Example:**
  - `0.75h`: Environment triage, reproduction of reported state, log trace analysis.
  - `1.75h`: Deep code walkthrough, cross-referencing module boundaries, edge-case analysis.
  - `1.0h`: Patch construction, defensive validation, regression testing.
  - `0.5h`: Sync with stakeholders, ticket documentation, technical summary.
- **Daily Standup Summary (3 bullets):**
  - **Yesterday:** Isolated root cause in `<module>`, audited dependency impact, drafted patch.
  - **Today:** Finalizing edge-case validation, verifying regression tests, closing ticket.
  - **Blockers:** None (or awaiting pipeline execution).

### Step 5: Browser & Jira Assistant Integration

When user references browser:
1. Inspect current page via browser tools.
2. Locate Jira issue summary / description fields or Jira Assistant worklog modal.
3. Supply exact text blocks formatted for instant copy-paste into target input fields.
