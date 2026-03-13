---
title: Allocation
type: screen
module: Admin Portal
route: /admin/allocation
status: built
created: 2026-03-12
updated: 2026-03-12
---

# Allocation

## Route
`/admin/allocation`

## Screenshots
![[screenshots/admin-portal/allocation-page.png]]
![[screenshots/admin-portal/allocation-with-project.png]]

## Purpose
The Allocation screen is the admin-side control center for creating and managing allocation campaigns. Allocation is one of the most critical steps in the HOABL/Xanadu business flow — it is the moment when registered customers are given the opportunity to select or be assigned specific units. This screen allows admin to define campaign parameters (name, type, time window), launch campaigns, and track their status. The allocation campaign directly controls what customers see during unit selection and the "Allocation Opened" banner on the [[modules/admin-portal/Customers|Customers]] page.

## Requirements Reference
From `initial_project_overview.md`:
- "Allocation is one of the most important parts of the product"
- "Different allocation modes have been discussed: static allocation, dynamic allocation, physical-event style allocation flows, developer-controlled assignment vs customer choice"
- "Allocation configuration" — listed under Admin Portal Scope
- "allocation changes: customer experience, booking urgency, operational complexity, data ownership and history tracking"

## Functional Description

### New Allocation Campaign
1. Admin selects the Project from a dropdown (observed: "Xanadu Test Project" is the only option)
2. Admin enters a Campaign Name
3. Admin selects the Allocation Type — default is "Static"
4. Admin sets Start Time (IST) using a date-time picker
5. Admin sets End Time (IST) using a date-time picker
6. Admin optionally enters a Description/Notes (max 255 characters)
7. Admin can click "Reset" to clear the form or "Save Campaign" to create the campaign

### Campaign List
1. Below the form, a campaign list table displays all existing campaigns
2. Filters available: Project, Status, Types, and search by campaign name
3. Table columns: Campaign Name, Allocation Type, Start Time, End Time, Status, Actions
4. Admin can manage campaigns from the Actions column

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Project selector | Dropdown | Selects target project; observed option: "Xanadu Test Project" |
| Campaign Name | Text input | Name for the allocation campaign |
| Allocation Type | Dropdown/Radio | Type of allocation; default: "Static" |
| Start Time | DateTime picker | Campaign start in IST |
| End Time | DateTime picker | Campaign end in IST |
| Description/Notes | Textarea | Optional; max 255 characters |
| Reset | Button | Clears the campaign form |
| Save Campaign | Button | Creates/saves the allocation campaign |
| Project filter | Dropdown | Filters campaign list by project |
| Status filter | Dropdown | Filters by campaign status |
| Types filter | Dropdown | Filters by allocation type |
| Search by name | Search input | Text search across campaign names |
| Campaign Name column | Table column | Name of the campaign |
| Allocation Type column | Table column | Static or other allocation type |
| Start Time column | Table column | Campaign start datetime |
| End Time column | Table column | Campaign end datetime |
| Status column | Table column | Campaign status (e.g., Active, Completed, Scheduled) |
| Actions column | Table column | Campaign management actions |

## Business Rules
- Allocation campaigns are project-scoped — admin must select a project before creating a campaign
- The default Allocation Type is "Static" — this aligns with requirements mentioning "static allocation" as one of the modes
- Campaigns have a defined time window (Start Time to End Time) — this controls the "confirmation window" customers see (e.g., "Confirmation window will close in 1d 12h 12m" observed in the customer portal)
- The campaign time window is in IST (Indian Standard Time)
- Description/Notes field has a 255-character limit
- Only one project ("Xanadu Test Project") is available in the UAT environment — the multi-project selector confirms the platform's multi-project architecture
- An active campaign triggers the "Allocation Opened" banner on the [[modules/admin-portal/Customers|Customers]] page

> [!NOTE] Inferred — not confirmed in requirements
> The "Static" allocation type likely means customers select their own units from the available inventory during the campaign window — as opposed to "Dynamic" allocation where the system or admin assigns units. This matches the requirements discussion of "developer-controlled assignment vs customer choice."

> [!NOTE] Inferred — not confirmed in requirements
> Campaign status likely follows a lifecycle: Scheduled → Active → Completed (or Cancelled). The time window Start/End controls automatic transitions between Scheduled and Active states.

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Default | Campaign creation form and campaign list | ![[screenshots/admin-portal/allocation-page.png]] |
| Project Selected | Form with project selected, showing campaign options | ![[screenshots/admin-portal/allocation-with-project.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Allocation configuration | initial_project_overview.md | ✅ Yes — campaign creation and management |
| Static allocation | initial_project_overview.md | ✅ Yes — "Static" is the default type |
| Dynamic allocation | initial_project_overview.md | ❓ Not verified — only "Static" observed as default; need to check dropdown options |
| Developer-controlled assignment vs customer choice | initial_project_overview.md | ⚠️ Partial — Allocation Type field may control this |
| Multi-project support | initial_project_overview.md | ✅ Yes — project selector present |
| Allocation time window | initial_project_overview.md | ✅ Yes — Start Time and End Time fields |

## Related Screens
- [[modules/admin-portal/Customers|Customers]] — "Allocation Opened" banner reflects active campaign; Allocation Status column shows per-registration state
- [[modules/admin-portal/Config|Config]] — tower activation controls which towers are available during allocation
- [[modules/admin-portal/Tower-View|Tower View]] — visual inventory view showing unit availability during allocation
- [[modules/allocation-engine/unit-selection|Unit Selection]] — customer-facing unit selection triggered by an active allocation campaign
- [[modules/customer-portal/allotment|Customer Allotment]] — customer view of their allocated unit and confirmation window

## BA Notes
> [!NOTE]
> The allocation screen confirms that the platform supports campaign-based allocation with defined time windows. This is a key architectural decision — allocation is event-driven, not always-on.

> [!QUESTION]
> What allocation types are available beyond "Static"? The requirements mention dynamic allocation and physical-event style flows. Are these implemented as separate allocation types in the dropdown, or are they planned for future releases?

> [!QUESTION]
> How does the allocation campaign interact with the "Assign Unit" action on the Customers page? Can admin manually assign units outside of an active campaign window?

> [!QUESTION]
> What happens to in-progress unit selections when a campaign End Time is reached? Are customers given a grace period, or are selections immediately released? This relates to the "Paying Now" status timeout question in [[UNANSWERED-QUESTIONS]].
