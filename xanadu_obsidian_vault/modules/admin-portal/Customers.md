---
title: Customers (Registration Management)
type: screen
module: Admin Portal
route: /admin/customers
status: built
created: 2026-03-12
updated: 2026-03-12
---

# Customers (Registration Management)

## Route
`/admin/customers` — this is the **landing page** of the Admin Portal after login.

## Screenshots
![[screenshots/admin-portal/admin-customers-landing.png]]
![[screenshots/admin-portal/customers-filters-open.png]]
![[screenshots/admin-portal/customers-more-actions.png]]

## Purpose
The Customers screen is the primary operational view for managing all customer registrations across the project. It serves as the Admin Portal's landing page, providing a welcome dashboard with summary statistics, a full registration table with 9,380 records, and actions for managing registration lifecycle — including assignment, cancellation, confirmation, and home loan processing. This is where admin and operations staff spend most of their time triaging registrations, monitoring allocation status, and performing bulk operations.

## Requirements Reference
From `initial_project_overview.md`:
- "Registration captures expression of interest, not actual unit assignment" — this screen displays the full registration pipeline
- "registration rule configuration" and "registration open/close handling" — the banner shows "Allocation Opened" reflecting current state
- "Admin is effectively the control center for how each project runs" — this landing page provides at-a-glance metrics and drill-down capabilities
- "CP approval and view management" — Growth Partner column links registrations to their originating Channel Partner
- "home-loan discount handling" — Home Loan Details column and Home Loan Approval action

## Functional Description
1. Admin logs in and lands on `/admin/customers` — the welcome message reads "Welcome, Suyash D"
2. Summary stat cards display across the top:
   - **Registered**: 8,432
   - **Inactive Registrations**: 6
   - **Cancelled Registrations**: 948
   - **KYC Pending (Booked)**: 54
   - **Confirmed (Paid+KYC)**: 36
   - **Active Towers**: 3
3. A banner announces "Allocation Opened" — indicating the current allocation campaign state
4. The registration table loads with 9,380 records, paginated at 10 per page (938 pages)
5. Admin can search by phone number or apply column-specific filters (Growth Partner, HV Code, etc.)
6. Admin can inspect individual rows to see Registration Details, Growth Partner, Phone, Home Loan Details, Confirmation Number, Allotted Unit, Allocation Status, Confirmation, Process Status
7. Admin can perform per-row actions:
   - **Delete** — remove a registration
   - **More** — opens sub-menu with **Assign Unit** and **Home Loan Approval**
8. Admin can perform bulk actions:
   - **Cancel Bulk Units** — cancel multiple registrations at once
   - **Filter** — apply advanced filters
   - **Refresh** — reload table data
   - **Download** — export registration data

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Welcome message | Text | "Welcome, Suyash D" — displays logged-in admin's name |
| Registered stat card | Metric card | Count: 8,432 — total active registrations |
| Inactive Registrations stat card | Metric card | Count: 6 — registrations marked inactive |
| Cancelled Registrations stat card | Metric card | Count: 948 — cancelled registrations |
| KYC Pending (Booked) stat card | Metric card | Count: 54 — booked customers awaiting KYC completion |
| Confirmed (Paid+KYC) stat card | Metric card | Count: 36 — fully confirmed customers (payment + KYC done) |
| Active Towers stat card | Metric card | Count: 3 — towers currently active for allocation |
| Allocation Opened banner | Alert/Banner | Announces current allocation state |
| Registration table | Data table | 9,380 records; columns listed below |
| Registration Details | Table column | Registration ID following pattern `GHNG-{10-digit}-{letter}` |
| Growth Partner | Table column | Channel Partner associated with the registration |
| Phone | Table column | Customer phone number |
| Home Loan Details | Table column | Home loan application status |
| Confirmation Number | Table column | Booking confirmation reference |
| Allotted Unit | Table column | Unit assigned during allocation |
| Allocation Status | Table column | Current allocation state |
| Confirmation | Table column | Confirmation status |
| Process Status | Table column | Overall process lifecycle status |
| Actions | Table column | Delete, More (Assign Unit, Home Loan Approval) |
| Search by Phone | Search input | Filter registrations by customer phone number |
| Column filters | Filter dropdowns | Column-specific filters (Growth Partner, HV Code, etc.) |
| Cancel Bulk Units | Button | Bulk cancellation action |
| Filter | Button | Opens advanced filter panel |
| Refresh | Button | Reloads table data |
| Download | Button | Exports registration data |
| Pagination | Pagination control | 10 records per page, 938 pages total |

## Business Rules
- The Customers screen is the default landing page for the Admin Portal — admin lands here after login, not on a separate dashboard
- Registration IDs follow the pattern `GHNG-{10-digit}-{letter}` — the "GHNG" prefix likely maps to the project or phase code
- Summary stats provide a funnel view: Registered (8,432) → Booked with KYC Pending (54) → Confirmed Paid+KYC (36) — showing significant drop-off from registration to confirmation
- Active Towers (3) matches the tower configuration observed in [[modules/admin-portal/Config|Config]] (Crest, Crown, Blossom are active)
- The "Allocation Opened" banner reflects the current allocation campaign state — this is likely controlled from the [[modules/admin-portal/Allocation|Allocation]] screen
- Growth Partner column links each registration to the originating Channel Partner, supporting CP attribution and commission tracking
- Assign Unit action enables admin to manually assign a unit to a registration — this is the admin-side equivalent of customer unit selection during allocation
- Home Loan Approval action suggests admin involvement in the home loan workflow, not just customer self-service
- Bulk cancellation is available via "Cancel Bulk Units" — also available via file upload in [[modules/admin-portal/Config|Config]]

> [!NOTE] Inferred — not confirmed in requirements
> The 9,380 total registration records versus 8,432 "Registered" stat suggests some records are in transitional or cancelled states not counted as "Registered." The exact relationship between total table rows and the stat cards needs clarification.

> [!NOTE] Inferred — not confirmed in requirements
> The Confirmation Number column and "Confirmed (Paid+KYC)" stat suggest that a registration becomes "confirmed" only when both payment AND KYC are completed. This aligns with the post-booking journey described in requirements.

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Landing / Default | Full table with stat cards and "Allocation Opened" banner | ![[screenshots/admin-portal/admin-customers-landing.png]] |
| Filters Open | Column-specific filter panel expanded | ![[screenshots/admin-portal/customers-filters-open.png]] |
| More Actions | Per-row action menu showing Assign Unit and Home Loan Approval | ![[screenshots/admin-portal/customers-more-actions.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Admin operational control center | initial_project_overview.md | ✅ Yes — this is the landing page |
| Registration rule configuration visibility | initial_project_overview.md | ✅ Yes — stat cards and banner show registration state |
| CP approval and view management | initial_project_overview.md | ✅ Yes — Growth Partner column links to CP |
| Home-loan discount handling | initial_project_overview.md | ✅ Yes — Home Loan Details column + Home Loan Approval action |
| Allocation setup visibility | initial_project_overview.md | ✅ Yes — Allocation Status column and Allotted Unit column |
| Registration captures interest, not unit assignment | initial_project_overview.md | ✅ Yes — separate Registered vs Allotted Unit states |
| Inventory control (unit assignment) | initial_project_overview.md | ✅ Yes — Assign Unit action available per registration |

## Related Screens
- [[modules/admin-portal/Admin-Login|Admin Login]] — authentication entry point before landing here
- [[modules/admin-portal/Config|Config]] — tower configuration, bulk operations, and registration status management
- [[modules/admin-portal/Allocation|Allocation]] — allocation campaign management controlling the "Allocation Opened" state
- [[modules/admin-portal/Tower-View|Tower View]] — visual unit inventory showing available/sold/disabled status
- [[modules/admin-portal/Channel-Partners|Channel Partners]] — Growth Partner details referenced in the table
- [[modules/admin-portal/Sales-Managers|Sales Managers]] — sales staff managing customer relationships
- [[modules/customer-portal/Registration|Customer Registration]] — the customer-facing registration flow that populates this table

## BA Notes
> [!NOTE]
> This screen replaces the expected "Admin Dashboard" as the landing page. Previous documentation assumed a separate dashboard screen at `/admin/dashboard` — that route does not exist. The Customers screen IS the admin landing page and provides the dashboard-level metrics via its stat cards.

> [!NOTE]
> The discrepancy between 9,380 table records and 8,432 "Registered" stat card warrants investigation. The difference (948) exactly matches the "Cancelled Registrations" count, suggesting the table shows all records including cancelled ones but the Registered stat excludes them.

> [!QUESTION]
> What does the "Process Status" column track? Is it a workflow state machine covering the full lifecycle from Registration → Allocation → Booking → KYC → Confirmation?

> [!QUESTION]
> The registration ID pattern `GHNG-{10-digit}-{letter}` — what does the "GHNG" prefix stand for? Is it project-specific ("Growth Housing Naigaon")? Does it change per project?
