---
title: Sales Managers
type: screen
module: Admin Portal
route: /admin/sales-managers
status: built
created: 2026-03-12
updated: 2026-03-12
---

# Sales Managers

## Route
`/admin/sales-managers`

## Screenshots
![[screenshots/admin-portal/sales-managers.png]]
![[screenshots/admin-portal/add-sales-manager.png]]

## Purpose
The Sales Managers screen is the admin interface for managing the internal sales team. Sales Managers (SMs) play a critical role in the HOABL/Xanadu platform as the internal sales personas who participate in assisted conversion journeys — handling customer interactions, managing follow-ups, supporting site visits, and helping move customers from interest to booking. This screen allows admin to create, view, and edit Sales Manager profiles, including their role assignments and active/inactive status.

## Requirements Reference
From `initial_project_overview.md`:
- "Sales / SM / Team Leads — Internal sales personas participate in assisted conversion journeys"
- "handling customer interactions, managing follow-ups, participating in video-call based journeys, supporting site visits, capturing feedback"
- "There is explicit thinking around swim-lane based flows between admin, customer, and SM from registration to booking"

## Functional Description
1. Admin navigates to `/admin/sales-managers`
2. Page displays a table of 16 Sales Managers
3. Search functionality: search by name, email, or phone
4. "Add Sales Manager" button opens a side panel form
5. Table columns: First Name, Last Name, Email, Phone, Role, Status, Created At, Actions
6. **Roles** are displayed as color-coded badges:
   - **Sales Manager** — standard sales team member
   - **Sales Manager Admin** — elevated permissions within the sales team
7. **Status** indicators:
   - **Active** (green) — currently active in the system
   - **Inactive** (red) — deactivated
8. Per-row action: **Edit** button to modify SM details
9. Add Sales Manager form (side panel):
   - First Name (required)
   - Last Name (required)
   - Email (required)
   - Phone (required, 10 digits)
   - Role (required, dropdown selection)
   - Status toggle (Active/Inactive)
   - Create button to save
   - Cancel button to discard

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Search | Search input | Search by name, email, or phone |
| Add Sales Manager | Button | Opens side panel with creation form |
| First Name | Table column | SM first name |
| Last Name | Table column | SM last name |
| Email | Table column | SM email address |
| Phone | Table column | SM phone number |
| Role | Table column | Badge: Sales Manager or Sales Manager Admin |
| Status | Table column | Badge: Active (green) or Inactive (red) |
| Created At | Table column | Date the SM record was created |
| Edit | Action button | Opens edit form for the SM |
| First Name (form) | Text input | Required field |
| Last Name (form) | Text input | Required field |
| Email (form) | Text input | Required; email format validation |
| Phone (form) | Text input | Required; 10-digit validation |
| Role (form) | Dropdown | Required; Sales Manager or Sales Manager Admin |
| Status (form) | Toggle | Active/Inactive toggle |
| Create | Button | Saves new SM record |
| Cancel | Button | Discards form and closes panel |

## Business Rules
- Sales Managers are internal platform users — not customers or Channel Partners
- Two SM roles exist:
  - **Sales Manager** — standard role for customer interaction and conversion support
  - **Sales Manager Admin** — elevated role with additional permissions (likely reporting access, team management, or approval authority)
- SMs can be set to Active or Inactive — inactive SMs are presumably removed from active assignment pools
- Phone number validation requires exactly 10 digits — consistent with Indian mobile number format
- All form fields (First Name, Last Name, Email, Phone, Role) are required for SM creation
- Currently 16 Sales Managers in the system
- SMs appear in the [[modules/admin-portal/Channel-Partners|Channel Partners]] table (SM Name, SM Email ID, SM Mobile Number columns) — confirming the SM-to-CP mapping
- SM data can also be bulk-uploaded via the Sales Managers card in [[modules/admin-portal/Config|Config]]

> [!NOTE] Inferred — not confirmed in requirements
> The distinction between "Sales Manager" and "Sales Manager Admin" roles is not described in the raw requirements. The requirements mention "Sales / SM / Team Leads" as a persona group, but the specific role hierarchy within SMs (standard vs admin) appears to be an implementation detail.

> [!NOTE] Inferred — not confirmed in requirements
> The Edit action likely opens a form similar to the Add form, pre-populated with the SM's current data. Whether admin can change an SM's role (promote/demote) or only modify contact details is not confirmed.

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Default listing | Table of 16 Sales Managers with search | ![[screenshots/admin-portal/sales-managers.png]] |
| Add Sales Manager | Side panel form for creating a new SM | ![[screenshots/admin-portal/add-sales-manager.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Internal sales personas (SM) | initial_project_overview.md | ✅ Yes — SM creation and management |
| SM involvement in assisted conversion | initial_project_overview.md | ⚠️ Partial — SM profiles managed here; assignment to customers/CPs managed elsewhere |
| Swim-lane flows between admin, customer, and SM | initial_project_overview.md | ❓ Not verified on this screen |
| Team Lead role | initial_project_overview.md | ⚠️ Partial — "Sales Manager Admin" may serve as Team Lead equivalent |

## Related Screens
- [[modules/admin-portal/Channel-Partners|Channel Partners]] — SM-to-CP mapping visible in the CP table columns
- [[modules/admin-portal/Config|Config]] — Sales Managers card provides bulk upload capability
- [[modules/admin-portal/Customers|Customers]] — SMs may be referenced in customer registration management workflows

## BA Notes
> [!NOTE]
> The Sales Managers screen is a straightforward CRUD interface — simpler than most other admin screens. This suggests SM management is a foundational data setup activity, with the more complex SM workflows (customer assignment, follow-up tracking, performance analytics) handled in other parts of the platform.

> [!NOTE]
> Two channels exist for managing SM data: this screen (individual CRUD) and the Config page's Sales Managers card (bulk file upload). This dual-path pattern is common in admin systems for supporting both one-off changes and bulk onboarding.

> [!QUESTION]
> What are the specific permission differences between "Sales Manager" and "Sales Manager Admin" roles? Does SM Admin have access to additional admin screens, or does it affect visibility/authority within the sales workflow only?

> [!QUESTION]
> How are Sales Managers assigned to Channel Partners? Is it done from this screen, from the Channel Partners screen, or via the bulk upload in Config? The SM-to-CP mapping columns in the Channel Partners table suggest it is maintained elsewhere.
