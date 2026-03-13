---
title: JBP Dashboard
type: screen
module: CP Portal
route: /jbp
status: built
created: 2026-03-10
updated: 2026-03-10
---

# JBP Dashboard

## Route
`/jbp`

## Screenshot
![[screenshots/cp-portal/jbp.png]]

## Purpose
The JBP (Joint Business Plan) Dashboard is the planning hub where Channel Partners submit, track, and manage their business plans for each sales cycle. JBP is a structured commitment from the CP outlining their planned activities, investment, manpower, and booking targets for a project launch.

## Requirements Reference
> "JBP planning"
> — `raw_requirements/initial_project_overview.md`, Channel Partner journey

## Functional Description
1. CP navigates to JBP from sidebar
2. The dashboard shows the current active JBP cycle with name, month, status, close date, and submission status
3. Three tabs organize the content:
   - **Current Cycle Entry** — shows current cycle's submission or empty state with "Add New JBP Entry" button
   - **JBP History** — table of past JBP submissions with view action
   - **Edit Requests** — table of edit requests with admin comments and statuses
4. CP can create a new JBP entry for the current cycle
5. CP can view past submissions and request edits

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Current Cycle banner | Info card | Shows cycle name, month (March 2026), status badge (ACTIVE), close date, submission status |
| Current Cycle Entry tab | Tab (default selected) | Shows current cycle submission or empty state |
| JBP History tab | Tab | Shows table of past submissions |
| Edit Requests tab | Tab | Shows table of edit requests with admin comments |
| Add New JBP Entry | Button (green) | Opens the JBP entry form |
| **JBP History table** | | |
| Cycle Name | Column | Name of the JBP cycle |
| Submitted On | Column | Date of submission |
| Status | Column | Status: Expired, Active, etc. |
| Version | Column | Version number of submission |
| View (eye icon) | Button | Opens submission detail modal |
| **Edit Requests table** | | |
| Cycle | Column | Cycle name for the edit request |
| Requested On | Column | Date of request |
| Status | Column | Status: CONSUMED, PENDING, etc. |
| Admin Comment | Column | Comment from admin on the edit request |
| Pagination | Controls | Page navigation + page size selector (10/page) |

## Business Rules
- JBP operates on a cycle-based model — each cycle has a name, active period, and close date
- CPs must submit their business plan before the cycle closes
- Submissions are versioned — edits create new versions
- Edit requests require admin approval — admin can add comments
- Edit request statuses observed: CONSUMED (used), implying time-limited edit windows
- JBP cycles expire after the close date

## Data
- Entities displayed: JBP cycles, submissions, edit requests
- History entries observed: 3 past submissions (Test edit, QA Test Edit JBP request, launch 2.0)

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Current Cycle (empty) | No submission for current cycle | ![[screenshots/cp-portal/jbp.png]] |
| JBP History | List of past submissions | ![[screenshots/cp-portal/jbp-history.png]] |
| Edit Requests | List of edit requests with admin comments | ![[screenshots/cp-portal/jbp-edit-requests.png]] |
| Submission Detail | Modal showing full submission details | ![[screenshots/cp-portal/jbp-history-detail.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| JBP planning | initial_project_overview.md | ✅ Yes |

## Related Screens
- [[JBP Entry Form]] — form for creating/editing JBP entries
- [[Dashboard]] — JBP accessible from sidebar navigation

## BA Notes
> [!NOTE]
> The JBP submission detail modal reveals detailed fields: Brokerage to be Earned, Net Booking Commitment, Manpower Count, Investment Range, and various Yes/No resource requests (Inserts, Standees, Kiosk, Tele Callers, SMS Blast, WhatsApp Blast, Growth Hub). This is a comprehensive business planning tool.

> [!NOTE] Inferred — not confirmed in requirements
> The "CONSUMED" status on edit requests suggests that when an admin approves an edit request, the CP gets a time-limited window to make changes. Once used or expired, the status becomes CONSUMED.
