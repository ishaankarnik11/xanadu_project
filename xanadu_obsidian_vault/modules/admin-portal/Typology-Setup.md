---
title: Typology Setup
type: screen
module: Admin Portal
route: /admin/typology
status: superseded
created: 2026-03-12
updated: 2026-03-12
---

# Typology Setup

> [!WARNING] Superseded
> Typology configuration is handled through the **Configurations** page under the "Customer Actions Card" section, which has checkboxes for: Allow 1 Bed Growth Home (qty 4), Allow 2 Bed Growth Home (qty 5), Allow 2 Bed Rise Home (qty 4). See [[modules/admin-portal/Config|Configurations]]. The unit types (1 BHK Growth 323 sq.ft, 2 BHK Growth 485 sq.ft, 2 BHK Rise 621 sq.ft) are visible in the **Tower View** grid. See [[modules/admin-portal/Tower-View|Tower View]].

## Route
`/admin/typology` (expected — actual is part of `/admin/cms` Config page)

## Screenshot
> [!WARNING]
> No screenshot available — Admin Portal screens beyond login have not been accessed in the live application.

## Purpose
The Typology Setup screen allows admin users to define and manage unit types (typologies) for each project. Typologies represent different apartment configurations (e.g., 1BHK, 2BHK, 3BHK) with their associated areas, pricing, and availability. Customers select a typology during the registration process to express their interest.

## Requirements Reference
From `initial_project_overview.md`:
- "Inventory and typology setup" -- listed under Admin Portal Scope
- "Customer registers by creating a profile and selecting typology and quantity"
- "selecting typology and quantity" during registration

## Functional Description
1. Admin navigates to Typology Setup from the sidebar
2. Admin selects a project to configure typologies for
3. Screen displays existing typologies with their details
4. Admin can:
   - Create new typology (e.g., 1BHK, 2BHK, 3BHK, Penthouse)
   - Define area range (carpet area, built-up area)
   - Set pricing parameters
   - Map typology to available units in inventory
   - Activate/deactivate typologies for registration
5. Typology configuration determines what options customers see during registration

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Project selector | Dropdown | Choose which project's typologies to manage |
| Typology list | Table | Existing typologies with name, area, price range, unit count |
| Add Typology | Button | Create a new typology |
| Typology name | Text Input | e.g., "1 BHK", "2 BHK", "3 BHK", "Penthouse" |
| Carpet area | Number Input | Area in square feet/meters |
| Built-up area | Number Input | Total area including common areas |
| Base price | Number Input | Starting price for this typology |
| Unit mapping | Multi-select | Link specific units from inventory to this typology |
| Status | Toggle | Active / Inactive for registration visibility |
| Edit | Action Button | Modify existing typology |
| Delete | Action Button | Remove typology (with confirmation if units are mapped) |

> [!NOTE] Inferred -- not confirmed in requirements
> The specific typology attributes are inferred from standard real-estate platform patterns and the customer registration flow where typology selection occurs.

## Business Rules
- Typologies are project-scoped -- each project defines its own set of typologies
- Customers must select a typology during registration to express their interest
- Typology selection during registration does not assign a specific unit -- it captures preference
- Each typology maps to a subset of inventory units
- Typology availability may change based on inventory status (e.g., if all 2BHK units are booked, that typology may show as unavailable)

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Typology List | Overview of all typologies for a project | Not yet captured |
| Create/Edit Form | Typology creation or editing form | Not yet captured |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Typology setup | initial_project_overview.md | ❓ Not verified |
| Customer selects typology during registration | initial_project_overview.md | ❓ Not verified on admin side |

## Related Screens
- [[modules/admin-portal/Project-Setup|Project Setup]] -- project context
- [[modules/admin-portal/Inventory-Management|Inventory Management]] -- units mapped to typologies
- [[modules/admin-portal/Registration-Config|Registration Config]] -- typology selection during registration
- [[modules/customer-portal/Registration|Customer Registration]] -- customer-facing typology selection

## BA Notes
> [!WARNING]
> This screen has NOT been verified in the live application. Documentation is based on requirements from initial_project_overview.md.
