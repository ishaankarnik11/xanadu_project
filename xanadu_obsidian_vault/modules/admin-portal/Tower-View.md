---
title: Tower View
type: screen
module: Admin Portal
route: /admin/towers
status: built
created: 2026-03-12
updated: 2026-03-12
---

# Tower View

## Route
`/admin/towers`

## Screenshots
![[screenshots/admin-portal/towers-page.png]]
![[screenshots/admin-portal/tower-detail-crest.png]]

## Purpose
The Tower View screen provides a comprehensive visual representation of the project's unit inventory organized by tower. It is the admin's primary tool for understanding inventory distribution, monitoring sales progress, and inspecting individual unit details. This screen maps directly to the customer-facing unit selection grid but provides richer data including pricing, discounts, and download capabilities. It answers the critical operational questions: how many units are available, sold, or disabled across each tower?

## Requirements Reference
From `initial_project_overview.md`:
- "Inventory control" — listed as admin capability
- "Inventory and typology setup" — Tower View displays the result of inventory configuration
- "car-park inventory handling" — not visible here; car parks may be managed separately
- Unit statuses observed in customer portal (Available, Booked, Paying Now, Refuge) are administered from this view

## Functional Description
1. Admin navigates to `/admin/towers`
2. Summary bar displays aggregate stats:
   - **Towers**: Total 18, Active 3, Inactive 15
   - **Units**: Total 4,708, Sold 103, Available 3,912, Disabled 693
3. Left panel shows a **Tower Selector** — a list of all towers with their available unit counts
4. Admin selects a tower (e.g., "Crest") to load its inventory grid
5. The main area displays a **color-coded inventory grid** for the selected tower:
   - Tower Crest stats: 267 Total, 161 Available, 41 Sold, 0 Paying Now, 6 Refuge (R), 59 Disabled, 0 PBT
   - Grid shows 35 floors with 8 units per floor
   - Each cell is color-coded by status
6. **REFUGE** positions are marked at floors 8, 13, 18, 23, 28, 33 at the Unit-4 position
7. Right panel shows **Unit Details** when a unit is clicked:
   - Unit No
   - BHK type
   - Size (sq.ft.)
   - Agreement Value
   - Home Loan Offer Discount
   - Early Bird Benefit Discount
8. "Download unit registrations" button exports registration data for the selected tower
9. Unit types within Tower Crest:
   - 1 BHK Growth: 323 sq.ft.
   - 2 BHK Growth: 485 sq.ft.
   - 2 BHK Rise: 621 sq.ft.

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Towers Total | Stat | 18 total towers |
| Towers Active | Stat | 3 active towers |
| Towers Inactive | Stat | 15 inactive towers |
| Units Total | Stat | 4,708 total units across all towers |
| Units Sold | Stat | 103 units sold |
| Units Available | Stat | 3,912 units available for allocation |
| Units Disabled | Stat | 693 units disabled/inactive |
| Tower Selector (left panel) | List/Navigation | List of towers with available unit counts; click to load tower grid |
| Inventory Grid (main area) | Color-coded grid | Floors (rows) × Units (columns); each cell color-coded by status |
| Tower stats bar | Stat bar | Per-tower totals: Total, Available, Sold, Paying Now, Refuge (R), Disabled, PBT |
| Status legend | Legend | Color codes: Total, Available, Sold, Paying Now, Refuge (R), Disabled, PBT |
| REFUGE markers | Grid cell (special) | Fire safety refuge areas at specific floor/position intersections |
| Unit Details panel (right) | Detail panel | Shows Unit No, BHK, Size sq.ft., Agreement Value, Home Loan Offer Discount, Early Bird Benefit Discount |
| Download unit registrations | Button | Exports registration data for the selected tower |

## Business Rules
- The project has 18 towers total but only 3 are Active (Crest, Crown, Blossom) — matching [[modules/admin-portal/Config|Config]] tower configuration
- Total unit count (4,708) is the sum across all 18 towers, but only Active tower units (3,912 Available) are in the allocation pool
- Unit statuses:
  - **Available** — open for customer selection during allocation
  - **Sold** — unit is booked and confirmed
  - **Paying Now** — customer has initiated payment but not yet completed (transient state)
  - **Refuge (R)** — fire safety refuge areas, not sellable; located at floors 8, 13, 18, 23, 28, 33 at Unit-4 position (every 5th floor pattern)
  - **Disabled** — unit is deactivated, not available for allocation
  - **PBT** — status code observed in legend (0 units currently); meaning requires clarification
- Tower Crest has 35 floors with 8 units per floor (280 positions), minus Refuge positions = 267 sellable/trackable units
- Unit typologies and sizes:
  - **1 BHK Growth Home**: 323 sq.ft. (corresponds to "1 Bed Growth Home" in Config)
  - **2 BHK Growth Home**: 485 sq.ft. (corresponds to "2 Bed Growth Home" in Config)
  - **2 BHK Rise Home**: 621 sq.ft. (corresponds to "2 Bed Rise Home" in Config)
- Agreement Value, Home Loan Offer Discount, and Early Bird Benefit Discount are visible per unit — this confirms unit-level pricing granularity
- The "Download unit registrations" feature links inventory to the registration pipeline

> [!NOTE] Inferred — not confirmed in requirements
> Refuge areas follow a pattern of every 5th floor (8, 13, 18, 23, 28, 33) at the Unit-4 position. This is likely based on building fire safety codes rather than project configuration. The interval (every 5 floors) may be mandated by local fire safety regulations.

> [!NOTE] Inferred — not confirmed in requirements
> "PBT" status (0 units currently) is visible in the legend but not defined. It may stand for "Pre-Booking Transaction" or "Pending Bank Transfer" — needs clarification from the product team.

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Tower Overview | Summary stats and tower selector | ![[screenshots/admin-portal/towers-page.png]] |
| Tower Detail — Crest | Inventory grid for Tower Crest with unit details panel | ![[screenshots/admin-portal/tower-detail-crest.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Inventory control | initial_project_overview.md | ✅ Yes — visual inventory grid with status management |
| Inventory and typology setup | initial_project_overview.md | ✅ Yes — typologies visible (1 BHK Growth, 2 BHK Growth, 2 BHK Rise) |
| Unit statuses (Available, Booked, Sold, Paying Now, Refuge) | Observed in customer portal | ✅ Yes — all statuses present in admin grid |
| Home-loan discount handling | initial_project_overview.md | ✅ Yes — Home Loan Offer Discount visible per unit |
| Multi-tower project structure | initial_project_overview.md | ✅ Yes — 18 towers with tower selector |

## Related Screens
- [[modules/admin-portal/Config|Config]] — Tower Configuration toggles that control Active/Inactive state; "View Tower" links navigate to this screen
- [[modules/admin-portal/Customers|Customers]] — "Active Towers: 3" stat card matches Tower View Active count
- [[modules/admin-portal/Allocation|Allocation]] — allocation campaigns enable unit selection across active towers
- [[modules/allocation-engine/unit-selection|Unit Selection]] — customer-facing version of this grid (simpler, without pricing details)
- [[modules/admin-portal/Inventory-Management|Inventory Management]] — planned screen for unit CRUD operations (Tower View is read-focused)

## BA Notes
> [!NOTE]
> Tower View resolves the earlier question about tower names. The full list of 18 towers is: Crest, Crown, Blossom (Active) and Triumph, Prestige, Horizon, Radiance, Aspire, Pinnacle, Fortune, Bright, Grand, Dawn, Aura, Glory, Pride, Grace, Prime (Inactive). The Work Progress page previously showed only a subset of these.

> [!NOTE]
> The unit detail panel shows "Home Loan Offer Discount" and "Early Bird Benefit Discount" per unit. This suggests pricing is not purely typology-based — individual units may have different discount structures, possibly based on floor level, facing, or promotional campaigns.

> [!QUESTION]
> What does "PBT" mean in the status legend? It has 0 units currently but is listed as a valid status. Is it "Pre-Booking Transaction," "Pending Bank Transfer," or something else?

> [!QUESTION]
> The 693 Disabled units — are these permanently disabled (e.g., structural issues, utility rooms) or temporarily disabled (e.g., held for a future release phase)? Can they be re-enabled from the Config page?

> [!QUESTION]
> How is the "Agreement Value" per unit determined? Is it derived from a base rate per sq.ft. multiplied by area, or is it set individually per unit? This affects whether Unit Cost Update in Config is a per-unit or formula-based pricing system.
