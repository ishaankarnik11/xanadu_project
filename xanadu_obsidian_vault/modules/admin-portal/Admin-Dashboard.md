---
title: Admin Dashboard
type: screen
module: Admin Portal
route: /admin/dashboard
status: superseded
created: 2026-03-12
updated: 2026-03-12
---

# Admin Dashboard

> [!WARNING] Superseded
> There is no separate Admin Dashboard screen. After login, the admin lands directly on the **Customers / Registration Records** page at `/admin/customers`. See [[modules/admin-portal/Customers|Customers]] for the actual landing page documentation.

## Route
`/admin/dashboard` (expected — actual landing is `/admin/customers`)

## Screenshot
> [!WARNING]
> No screenshot available — Admin Portal screens beyond login have not been accessed in the live application.

## Purpose
The Admin Dashboard is expected to be the primary landing page after admin login. It would serve as the operational command center providing at-a-glance metrics and quick navigation to all administrative functions. This is where operations staff begin their daily workflows — checking registration volumes, booking statuses, pending CP approvals, support tickets, and payment exceptions.

## Requirements Reference
From `initial_project_overview.md`: "Admin is effectively the control center for how each project runs." The dashboard is the entry point to all admin capabilities including project setup, registration management, allocation, inventory, payments, CP management, analytics, and support.

## Functional Description
1. Admin logs in and lands on the Dashboard
2. Dashboard displays key operational metrics (expected):
   - Registration counts and trends
   - Active/pending bookings
   - Allocation status
   - CP approval queue size
   - Support ticket summary
   - Payment collection status
3. Dashboard provides navigation or quick links to all admin modules
4. Admin selects a module or metric to drill into detailed screens

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Navigation sidebar | Navigation | Expected to contain links to all admin modules: Projects, Inventory, Allocation, Payments, CP Management, Analytics, Support |
| Registration metrics | Dashboard widget | Registration counts, conversion rates |
| Booking metrics | Dashboard widget | Active bookings, pending confirmations |
| CP approval queue | Dashboard widget | Pending CP approvals requiring action |
| Payment summary | Dashboard widget | Collection status, pending payments |
| Support tickets | Dashboard widget | Open tickets, unresolved issues |
| Project selector | Dropdown/selector | Switch between projects (multi-project support) |

> [!NOTE] Inferred -- not confirmed in requirements
> The specific dashboard layout and widgets are inferred from the admin capabilities listed in requirements. The actual dashboard may differ significantly.

## Business Rules
- Admin dashboard should be project-contextual — metrics may be filtered by project
- The platform supports multiple projects in parallel, so the dashboard likely has a project selector or shows aggregate data
- Access is role-based — only authenticated admin users can view this screen

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Default | Dashboard with metrics loaded | Not yet captured |
| No Projects | Empty state when no projects exist | Not yet captured |
| Project Selected | Filtered view for a specific project | Not yet captured |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Admin operational control center | initial_project_overview.md | ⚠️ Partial — login confirmed, dashboard not verified |
| Multi-project support | initial_project_overview.md | ❓ Not verified |
| Analytics access | initial_project_overview.md | ❓ Not verified |

## Related Screens
- [[modules/admin-portal/Admin-Login|Admin Login]] -- authentication entry point
- [[modules/admin-portal/Project-Setup|Project Setup]] -- project management
- [[modules/admin-portal/Analytics-Dashboard|Analytics Dashboard]] -- detailed analytics

## BA Notes
> [!WARNING]
> This screen has NOT been verified in the live application. Documentation is based entirely on requirements from initial_project_overview.md. Live exploration is needed to confirm the actual layout, widgets, navigation structure, and available actions.

> [!NOTE] Inferred -- not confirmed in requirements
> The dashboard structure is inferred from similar admin portals in real-estate platforms and the listed admin capabilities. The actual implementation may use a different navigation pattern (e.g., top nav vs sidebar, module cards vs traditional dashboard).
