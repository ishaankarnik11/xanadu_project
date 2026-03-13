---
title: JBP Management
type: screen
module: Admin Portal
route: /admin/jbp-management
status: built
created: 2026-03-12
updated: 2026-03-12
---

# JBP Management

## Route
`/admin/jbp-management`

## Screenshots
![[screenshots/admin-portal/jbp-management.png]]
![[screenshots/admin-portal/jbp-submissions.png]]
![[screenshots/admin-portal/jbp-edit-requests.png]]

## Purpose
The JBP Management screen is the admin-side counterpart to the CP Portal's JBP (Joint Business Plan) functionality. It provides operations staff with tools to manage JBP cycles, review Channel Partner submissions, and process edit requests. JBP is a structured planning process where Channel Partners commit to business targets (brokerage, bookings) for defined cycles. This screen gives admin full visibility and control over the JBP lifecycle — from cycle creation to submission review to edit request adjudication.

## Requirements Reference
From `initial_project_overview.md`:
- "JBP planning" — listed under CP Portal scope; admin manages the cycles and reviews submissions
- "CP approval and view management" — JBP management is part of the broader CP oversight capability
- "JBP completion" — listed under Analytics and Reporting as an expected metric

## Functional Description

### Tab 1: Cycle Management
1. Admin can create a new cycle using the "Create Cycle" button
2. A Cycle Date Range filter allows filtering cycles by time period
3. The cycle table displays 27 cycles with columns: Cycle Name, Start Date, End Date, Status, Action
4. Cycle statuses: **OPEN** or **CLOSED**
5. Currently 1 OPEN cycle: `test_10_03_2026` (2026-03-10 to 2026-03-17)
6. All other 26 cycles are CLOSED
7. Actions:
   - **Close Cycle** button (available for OPEN cycles) — closes the cycle to new submissions
   - **Closed** label (disabled for already-closed cycles)

### Tab 2: Submissions
1. Displays "All Submissions" — a consolidated view of all CP JBP submissions
2. Filter and Refresh buttons for data management
3. Table columns: CP Name, HV Code, CP Email, CP Phone, Cycle, Submitted (date), Version, Action
4. Total: 1,647 submissions across all cycles
5. Version tracking — submissions can have multiple versions (revisions)
6. Action: **View** — opens the submission detail

### Tab 3: Edit Requests
1. Displays "All Edit Requests" — requests from CPs to modify their submitted JBP
2. Refresh button for data reload
3. Table columns: CP Name, HV Code, CP Phone, Cycle, Reason, Requested (date), Status, Action
4. Total: 14 edit requests
5. Edit request reasons observed:
   - Budget Change
   - Information Update
   - Technical Error
   - Strategy Shift
6. Edit request statuses: **EXPIRED**, **CONSUMED**
7. Action: **Reviewed** — marks the request as reviewed

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Cycle Management tab | Tab | First tab — cycle creation and management |
| Submissions tab | Tab | Second tab — all CP JBP submissions |
| Edit Requests tab | Tab | Third tab — CP edit requests |
| Create Cycle | Button | Opens cycle creation form/modal |
| Cycle Date Range filter | Date range picker | Filters cycle list by date range |
| Cycle Name | Table column | Identifier for the cycle (e.g., `test_10_03_2026`) |
| Start Date | Table column | Cycle start date |
| End Date | Table column | Cycle end date |
| Status (Cycle) | Table column | OPEN or CLOSED |
| Close Cycle | Action button | Closes an open cycle; disabled for already-closed cycles |
| Submissions filter | Filter controls | Filter submissions by various criteria |
| Submissions Refresh | Button | Reloads submission data |
| CP Name | Table column | Channel Partner name |
| HV Code | Table column | Channel Partner unique identifier code |
| CP Email | Table column | Channel Partner email address |
| CP Phone | Table column | Channel Partner phone number |
| Cycle (submission) | Table column | Which cycle the submission belongs to |
| Submitted | Table column | Date of submission |
| Version | Table column | Submission version number (supports revisions) |
| View (submission) | Action button | Opens submission detail view |
| Edit Requests Refresh | Button | Reloads edit request data |
| Reason | Table column | Reason for edit request (Budget Change, Information Update, Technical Error, Strategy Shift) |
| Requested | Table column | Date the edit was requested |
| Status (Edit Request) | Table column | EXPIRED or CONSUMED |
| Reviewed | Action button | Marks edit request as reviewed |

## Business Rules
- JBP operates on a **cycle-based model** — admin creates time-bounded cycles during which CPs submit their business plans
- Only one cycle can be OPEN at a time (observed: 1 of 27 is OPEN)
- A cycle has a defined Start Date and End Date — CPs must submit within this window
- Closing a cycle prevents new submissions — the "Close Cycle" action is a one-way operation
- CP submissions are **versioned** — CPs can revise their JBP within an open cycle, creating new versions
- Edit requests are the mechanism for CPs to request changes to already-submitted JBPs
- Edit request reasons are structured categories:
  - **Budget Change** — financial target revision
  - **Information Update** — data correction
  - **Technical Error** — system-related correction
  - **Strategy Shift** — business strategy revision
- Edit request statuses:
  - **EXPIRED** — the edit window has passed without action
  - **CONSUMED** — the edit request has been used/processed
- The HV Code is the unique Channel Partner identifier used across the platform — same code visible in [[modules/admin-portal/Channel-Partners|Channel Partners]] and [[modules/cp-portal/Dashboard|CP Dashboard]]
- 1,647 submissions across 27 cycles suggests approximately 60 submissions per cycle on average

> [!NOTE] Inferred — not confirmed in requirements
> The edit request statuses (EXPIRED, CONSUMED) suggest a time-limited approval window. "EXPIRED" means the admin did not act in time and the request lapsed. "CONSUMED" means the CP used the approved edit to submit a new version. There may be an intermediate "PENDING" or "APPROVED" status not visible in the current data.

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Cycle Management tab | Cycle list with 27 cycles, 1 OPEN | ![[screenshots/admin-portal/jbp-management.png]] |
| Submissions tab | All 1,647 CP JBP submissions | ![[screenshots/admin-portal/jbp-submissions.png]] |
| Edit Requests tab | 14 edit requests with reasons and statuses | ![[screenshots/admin-portal/jbp-edit-requests.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| JBP planning | initial_project_overview.md | ✅ Yes — full cycle management, submission review, and edit request handling |
| CP approval and view management | initial_project_overview.md | ✅ Yes — admin reviews CP submissions |
| JBP completion tracking | initial_project_overview.md (Analytics) | ⚠️ Partial — submission counts visible but no completion rate analytics on this screen |

## Related Screens
- [[modules/cp-portal/JBP-Dashboard|CP JBP Dashboard]] — the Channel Partner-facing JBP view where CPs see their submissions and cycles
- [[modules/cp-portal/JBP-Entry-Form|CP JBP Entry Form]] — the form CPs use to create and submit their JBP entries
- [[modules/admin-portal/Channel-Partners|Channel Partners]] — CP master data referenced by HV Code in submissions
- [[modules/admin-portal/Customers|Customers]] — registrations linked to CPs whose JBP commitments are tracked here

## BA Notes
> [!NOTE]
> The JBP Management screen confirms that JBP is a structured, admin-governed process — not a free-form planning tool. Admin controls the cycle lifecycle, and CPs operate within those boundaries.

> [!NOTE]
> The versioning system for submissions is important — it means CPs can iterate on their JBP within an open cycle. The edit request flow suggests that after initial submission, changes require admin awareness (if not explicit approval).

> [!QUESTION]
> Is there an "APPROVED" or "PENDING" status for edit requests that was not visible in the current data (which only shows EXPIRED and CONSUMED)? What is the full edit request lifecycle?

> [!QUESTION]
> The cycle naming convention `test_10_03_2026` appears to be a test name. What is the expected production naming convention for JBP cycles? Is it standardized (e.g., "Q1-2026", "March-2026") or free-form?

> [!QUESTION]
> How does the JBP submission version relate to the edit request flow? Does a CP need an approved edit request to create a new version, or can they freely submit new versions while the cycle is open?
