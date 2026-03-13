---
title: Project Setup / Management
type: screen
module: Admin Portal
route: /admin/projects
status: superseded
created: 2026-03-12
updated: 2026-03-12
---

# Project Setup / Management

> [!WARNING] Superseded
> No dedicated Project Setup screen was found. Project-level configuration (tower activation, registration status, unit management) is handled through the **Configurations** page at `/admin/cms`. See [[modules/admin-portal/Config|Configurations]]. The Allocation page also has a project selector showing "Xanadu Test Project" as the only project. See [[modules/admin-portal/Allocation|Allocation]].

## Route
`/admin/projects` (expected — not found as standalone screen)

## Screenshot
> [!WARNING]
> No screenshot available — Admin Portal screens beyond login have not been accessed in the live application.

## Purpose
The Project Setup screen allows admin users to create, configure, and manage real estate projects within the platform. Since HOABL/Xanadu is a multi-project platform, this is the foundational screen where each project's identity, configuration, and operational rules are established. Every other admin function (registration, inventory, allocation, payments) operates within the context of a project created here.

## Requirements Reference
From `initial_project_overview.md`:
- "project setup and management" -- listed as a primary admin capability
- "multiple projects should coexist in the same platform"
- "each tenant or project may have its own branding, rules, content, and operations"
- "permissions and reporting should remain isolated by tenant and project"

## Functional Description
1. Admin navigates to Project Setup from the dashboard or sidebar
2. Screen displays a list of existing projects with their status
3. Admin can create a new project:
   - Enter project name, location, developer details
   - Configure project-specific branding
   - Set project-level rules (registration, allocation, payments)
   - Upload project assets (images, documents)
4. Admin can edit existing project configuration
5. Admin can activate/deactivate projects
6. Project configuration cascades to all dependent screens (inventory, registration, allocation, etc.)

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Project list | Table/List | Shows all projects with name, status, creation date |
| Create Project | Button | Opens project creation form or wizard |
| Project name | Text Input | Required; unique across the platform |
| Project location | Text Input | Location/address of the real estate project |
| Developer/Builder | Selector | Associated developer entity (supports multi-tenancy) |
| Project status | Toggle/Dropdown | Active, Inactive, Draft |
| MahaRERA number | Text Input | Regulatory registration number |
| Project branding | File Upload | Logo, banner images for project-specific pages |
| Edit | Action Button | Opens project configuration for editing |
| Deactivate | Action Button | Deactivates a project (with confirmation) |

> [!NOTE] Inferred -- not confirmed in requirements
> The specific form fields and layout are inferred from requirements mentioning "project setup and management" and multi-tenancy support. The actual implementation may use a wizard-style flow or tabbed configuration.

## Business Rules
- Each project must have a unique identity within the platform
- Projects are the top-level organizational unit -- all other configurations (inventory, typology, registration rules, allocation rules, payment schedules) are scoped to a project
- MahaRERA registration is likely mandatory for Maharashtra-based projects (observed on login page)
- Project status affects visibility across all portals (Customer, CP, Public)
- Multi-tenancy: multiple developers can coexist, each with their own projects

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Project List | Default view showing all projects | Not yet captured |
| Create Project | Form/wizard for new project creation | Not yet captured |
| Edit Project | Configuration editing mode | Not yet captured |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Project setup and management | initial_project_overview.md | ❓ Not verified |
| Multiple projects coexist in same platform | initial_project_overview.md | ❓ Not verified |
| Project-level branding and rules | initial_project_overview.md | ❓ Not verified |
| Tenant/project isolation | initial_project_overview.md | ❓ Not verified |

## Related Screens
- [[modules/admin-portal/Admin-Dashboard|Admin Dashboard]] -- parent navigation
- [[modules/admin-portal/Inventory-Management|Inventory Management]] -- project-scoped inventory
- [[modules/admin-portal/Typology-Setup|Typology Setup]] -- project-scoped typologies
- [[modules/admin-portal/Registration-Config|Registration Config]] -- project-scoped registration rules
- [[modules/admin-portal/Allocation-Config|Allocation Config]] -- project-scoped allocation rules
- [[modules/admin-portal/Payment-Schedule-Setup|Payment Schedule Setup]] -- project-scoped payment schedules
- [[modules/admin-portal/Public-Page-Content|Public Page Content]] -- project-specific public content

## BA Notes
> [!WARNING]
> This screen has NOT been verified in the live application. Documentation is based entirely on requirements from initial_project_overview.md.

> [!NOTE] Inferred -- not confirmed in requirements
> The project setup screen is expected to be the most complex configuration screen in the admin portal, as it establishes the foundation for all other modules. It may be implemented as a multi-step wizard rather than a single form.
