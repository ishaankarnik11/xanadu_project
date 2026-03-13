---
title: Leads
type: screen
module: CP Portal
route: /leads
status: built
created: 2026-03-10
updated: 2026-03-10
---

# Leads

## Route
`/leads`

## Screenshot
![[screenshots/cp-portal/leads-reload.png]]

## Purpose
The Leads page is a dedicated listing screen where Channel Partners can view, search, filter, and manage all leads they have created. It provides tracking of lead status from initial send through registration and potential refund.

## Requirements Reference
> "lead tracking, lead creation"
> — `raw_requirements/initial_project_overview.md`, Channel Partner journey

## Functional Description
1. CP navigates to Leads from sidebar
2. A table displays all leads created by this CP
3. CP can filter leads by Status using a dropdown (Sent, Registered, Refunded)
4. CP can search leads by customer name or number using the Search Customer field
5. Each lead row shows: S.No, Applicant Name, Applicant Phone, Status, Date of Sent, and Action buttons
6. Actions available per lead: "Resend Notification" (share icon) and "Copy Link" (clipboard icon)
7. Pagination controls at the bottom allow page navigation and page size adjustment

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Leads heading | Text | Page title |
| Status | Dropdown filter | Options: Sent, Registered, Refunded |
| Search Customer | Text input | Search by customer name/number with magnifying glass icon |
| S.No | Table column | Sequential row number |
| Applicant Name | Table column | Name of the lead |
| Applicant Phone | Table column | Phone number of the lead |
| Status | Table column | Status badge: "Sent" (orange/yellow) |
| Date of Sent | Table column | Timestamp: "10-03-2026 12:39:13 PM" format |
| Resend Notification | Button (share icon) | Re-sends the registration notification/link to the lead |
| Copy Link | Button (clipboard icon) | Copies the referral/registration link for this lead |
| Pagination | Controls | Shows "1-1 of 1 items", page numbers, page size selector (10/page) |

## Business Rules
- Leads have three possible statuses: **Sent** (notification dispatched), **Registered** (customer completed registration), **Refunded** (registration fee refunded)
- The lead lifecycle is: Sent → Registered → (optionally) Refunded
- CPs can resend notifications to leads who haven't registered
- CPs can copy the registration link to share via other channels
- Lead creation happens on the [[Dashboard]], not on this page

## Data
- Entities displayed: Leads (customers referred by the CP)
- Sample data: 1 lead — "ishaan karnik", phone 6464841313, Status: Sent, Date: 10-03-2026 12:39:13 PM

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Default (with data) | Leads table with at least one lead | ![[screenshots/cp-portal/leads-reload.png]] |
| Status filter open | Dropdown showing filter options | ![[screenshots/cp-portal/leads-status-filter.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Lead creation | initial_project_overview.md | ✅ Yes (via Dashboard) |
| Lead tracking / listing | initial_project_overview.md | ✅ Yes |

## Related Screens
- [[Dashboard]] — lead creation form and Customers table
- [[KYC]] — customer KYC status may relate to lead conversion

## BA Notes
> [!NOTE]
> The Leads page is a view-only listing — lead creation happens on the Dashboard. This separation means CPs must go to the Dashboard to create a new lead, then come here to track status.

> [!NOTE] Inferred — not confirmed in requirements
> The "Refunded" status in the filter dropdown suggests a refund flow exists for registration fees. This is consistent with the requirements mention of registration fees (free, fixed, or per-unit), but the refund workflow itself is not described in requirements.

> [!QUESTION]
> What triggers the transition from "Sent" to "Registered" status? Is it automatic when the customer completes registration via the referral link, or does it require admin action?
