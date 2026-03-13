---
title: Inventory Management
type: screen
module: Admin Portal
route: /admin/inventory
status: superseded
created: 2026-03-12
updated: 2026-03-12
---

# Inventory Management

> [!WARNING] Superseded
> Inventory management is done through the **Tower View** screen at `/admin/towers`. See [[modules/admin-portal/Tower-View|Tower View]] for the actual screen documentation. Additionally, bulk unit operations (status updates, cost updates) are managed through the **Configurations** page. See [[modules/admin-portal/Config|Configurations]].

## Route
`/admin/inventory` (expected — actual is `/admin/towers`)

## Screenshot
> [!WARNING]
> No screenshot available — Admin Portal screens beyond login have not been accessed in the live application.

## Purpose
The Inventory Management screen allows admin users to manage the complete unit inventory for each project. This includes creating towers/buildings, defining floors and unit positions, setting unit statuses (available, booked, sold, refuge), and managing the overall supply of sellable units. Inventory is the foundation for the allocation and booking flows.

## Requirements Reference
From `initial_project_overview.md`:
- "inventory control" -- listed as admin capability
- "Inventory and typology setup" -- listed under Admin Portal Scope
- "car-park inventory handling" -- separate inventory type managed by admin
- Unit selection grid observed in customer portal shows towers (Crest, Blossom), floors (1-38+), and unit positions with statuses

## Functional Description
1. Admin navigates to Inventory Management from the sidebar
2. Admin selects a project to manage inventory for
3. Screen displays the inventory structure:
   - Towers/Buildings within the project
   - Floors within each tower
   - Units on each floor with their status
4. Admin can:
   - Add new towers/buildings
   - Define floor plans (number of floors, units per floor)
   - Set unit details (unit number, area, facing, floor)
   - Mark units as available, reserved, blocked, or refuge
   - Upload or link floor plans
5. Admin manages unit status transitions (available to blocked, etc.)
6. Inventory updates are reflected in real-time on the customer-facing unit selection grid

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Project selector | Dropdown | Choose which project's inventory to manage |
| Tower/Building list | Table/Tabs | List of towers in the project (observed: Crest, Blossom, Prestige, Triumph, Crown, Horizon, Radiance, Aspire) |
| Add Tower | Button | Create a new tower/building |
| Floor grid | Grid/Table | Visual representation of floors and unit positions |
| Unit detail panel | Side panel/Modal | Detailed view of a single unit (area, typology, status, pricing) |
| Unit status | Dropdown | Available / Booked / Sold / Blocked / Paying Now / Refuge |
| Bulk status update | Action | Change status for multiple units at once |
| Import inventory | Button | Bulk upload inventory from spreadsheet |
| Export inventory | Button | Download current inventory as spreadsheet |

> [!NOTE] Inferred -- not confirmed in requirements
> The inventory management UI structure is inferred from the customer-facing unit selection grid and requirements. The actual admin interface may use a different layout.

## Business Rules
- Inventory is project-scoped -- each project has its own set of towers, floors, and units
- Unit statuses observed on customer portal: Available (green), Selected (blue), Paying Now (orange), Booked (grey), Refuge (special floor positions)
- Refuge units are at specific floor positions (observed at floors 8, 13, 18, 23, 28, 33 at Unit-4 position) -- these are fire safety refuge areas, not sellable units
- Tower names observed: Crest, Blossom (in unit selection), Prestige, Triumph, Crown, Horizon, Radiance, Aspire (in work progress) -- see [[UNANSWERED-QUESTIONS]] Q-2 for mismatch
- Inventory changes must cascade to the customer-facing allocation and unit selection screens
- Car-park inventory is a separate inventory type (see [[modules/admin-portal/Car-Park-Inventory|Car-Park Inventory]])

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Inventory Overview | Tower-level view of all inventory | Not yet captured |
| Tower Detail | Floor-by-floor unit grid for a specific tower | Not yet captured |
| Unit Detail | Individual unit configuration | Not yet captured |
| Import | Bulk inventory import screen | Not yet captured |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Inventory control | initial_project_overview.md | ❓ Not verified |
| Inventory and typology setup | initial_project_overview.md | ❓ Not verified |
| Car-park inventory handling | initial_project_overview.md | ❓ Not verified (see separate screen) |

## Related Screens
- [[modules/admin-portal/Project-Setup|Project Setup]] -- project context for inventory
- [[modules/admin-portal/Typology-Setup|Typology Setup]] -- unit types within inventory
- [[modules/admin-portal/Car-Park-Inventory|Car-Park Inventory]] -- car park units
- [[modules/admin-portal/Allocation-Config|Allocation Config]] -- allocation rules depend on inventory
- [[modules/customer-portal/Unit-Selection|Unit Selection]] -- customer-facing view of inventory

## BA Notes
> [!WARNING]
> This screen has NOT been verified in the live application. Documentation is based on requirements and observations from the customer-facing unit selection grid.

> [!QUESTION]
> Are refuge units (fire safety areas at regular floor intervals) configured per project, or are they based on a fixed building code formula? See [[UNANSWERED-QUESTIONS]] Q-13.

> [!QUESTION]
> Why do tower names differ between the Unit Selection screen (Crest, Blossom) and Work Progress screen (Crest, Prestige, Triumph, Crown, Horizon, Radiance, Aspire)? See [[UNANSWERED-QUESTIONS]] Q-2.
