---
title: Configurations
type: screen
module: Admin Portal
route: /admin/cms
status: built
created: 2026-03-12
updated: 2026-03-12
---

# Configurations

## Route
`/admin/cms` — accessed via the "Config" navigation item.

## Screenshots
![[screenshots/admin-portal/config-page.png]]
![[screenshots/admin-portal/config-full-page.png]]

## Purpose
The Configurations screen is the central administrative control panel for managing tower availability, registration data, unit inventory, pricing, bulk operations, and customer action rules. It consolidates multiple configuration concerns into a single page with distinct operational cards. This is the primary screen where admin staff manage the structural and operational parameters that govern the customer-facing experience — from which towers are active for allocation to what typologies customers can register for.

## Requirements Reference
From `initial_project_overview.md`:
- "registration rule configuration" — Registration Status and Customer Actions cards
- "inventory control" — Unit Status and Unit Cost Update cards
- "allocation setup" — Tower Configuration controls which towers are available for allocation
- "Inventory and typology setup" — Tower Configuration, Unit Status, Customer Actions with typology checkboxes
- "CP approval and view management" — Sales Managers card for SM data management
- "registration open/close handling" — Registration Status card for bulk activation/deactivation

## Functional Description

### 1. Tower Configuration
1. Displays all 18 towers with Active/Inactive toggle for each
2. Currently Active towers: **Crest**, **Crown**, **Blossom** (3 of 18)
3. Currently Inactive towers: Triumph, Prestige, Horizon, Radiance, Aspire, Pinnacle, Fortune, Bright, Grand, Dawn, Aura, Glory, Pride, Grace, Prime (15 of 18)
4. Each tower has a "View Tower" link navigating to [[modules/admin-portal/Tower-View|Tower View]]
5. "Update Tower Configuration" button saves toggle changes

### 2. Registration Status
1. Provides Sample File Download to get the expected CSV/Excel format
2. Admin uploads a file containing registration status updates
3. Admin clicks Submit to process the file
4. Stats displayed: 8,436 active registrations, 6 inactive registrations

### 3. Unit Status
1. Same upload pattern: Sample File Download → Upload File → Submit
2. Stats displayed: 3,912 active units, 693 inactive (disabled) units

### 4. Unit Cost Update
1. "Available Unit Inventory Download" — downloads current unit pricing data
2. Admin modifies pricing and uploads the updated file
3. Submit processes the cost changes
4. Same unit stats: 3,912 active, 693 inactive units

### 5. Bulk Booking Cancellation
1. Sample File Download → Upload File → Submit
2. Processes multiple booking cancellations from a single file

### 6. Bulk Registration Cancellation
1. Sample File Download → Upload File → Submit
2. Processes multiple registration cancellations from a single file

### 7. Customer Actions Card
1. **Allow Additional Registrations** toggle — Active/Inactive
2. Typology checkboxes with quantity limits:
   - Allow 1 Bed Growth Home — quantity: 4
   - Allow 2 Bed Growth Home — quantity: 5
   - Allow 2 Bed Rise Home — quantity: 4
3. Submit button saves changes

### 8. Sales Managers
1. Sample File Download → Upload File → Submit
2. Bulk upload/update of Sales Manager data

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Tower Configuration section | Card | Lists 18 towers with Active/Inactive toggles |
| Tower Active/Inactive toggle | Toggle switch | Per-tower; controls whether tower appears in allocation |
| View Tower link | Hyperlink | Navigates to Tower View for that tower |
| Update Tower Configuration | Button | Saves all tower toggle changes |
| Registration Status — Sample File Download | Button/Link | Downloads template file for registration status upload |
| Registration Status — Upload File | File input | Accepts registration status file |
| Registration Status — Submit | Button | Processes uploaded file; stats: 8,436 active, 6 inactive |
| Unit Status — Sample File Download | Button/Link | Downloads template for unit status upload |
| Unit Status — Upload File | File input | Accepts unit status file |
| Unit Status — Submit | Button | Processes file; stats: 3,912 active, 693 inactive |
| Unit Cost Update — Available Unit Inventory Download | Button/Link | Downloads current unit inventory with pricing |
| Unit Cost Update — Upload File | File input | Accepts updated pricing file |
| Unit Cost Update — Submit | Button | Processes pricing updates |
| Bulk Booking Cancellation — Sample File Download | Button/Link | Downloads template for booking cancellation |
| Bulk Booking Cancellation — Upload File | File input | Accepts cancellation file |
| Bulk Booking Cancellation — Submit | Button | Processes bulk booking cancellations |
| Bulk Registration Cancellation — Sample File Download | Button/Link | Downloads template for registration cancellation |
| Bulk Registration Cancellation — Upload File | File input | Accepts registration cancellation file |
| Bulk Registration Cancellation — Submit | Button | Processes bulk registration cancellations |
| Allow Additional Registrations | Toggle | Active/Inactive — controls whether customers can add more registrations |
| Allow 1 Bed Growth Home | Checkbox + quantity | Typology toggle with max quantity (4) |
| Allow 2 Bed Growth Home | Checkbox + quantity | Typology toggle with max quantity (5) |
| Allow 2 Bed Rise Home | Checkbox + quantity | Typology toggle with max quantity (4) |
| Customer Actions Submit | Button | Saves customer action configuration |
| Sales Managers — Sample File Download | Button/Link | Downloads SM data template |
| Sales Managers — Upload File | File input | Accepts SM data file |
| Sales Managers — Submit | Button | Processes SM data upload |

## Business Rules
- Only 3 of 18 towers are Active (Crest, Crown, Blossom) — this matches the "Active Towers: 3" stat on the [[modules/admin-portal/Customers|Customers]] landing page
- Tower activation/deactivation directly controls which towers appear in the customer-facing allocation and unit selection screens
- Registration Status file upload allows bulk activation/deactivation of registrations — the stats (8,436 active, 6 inactive) align closely with Customers page stats (8,432 Registered)
- Unit Status management shows 3,912 active and 693 inactive (disabled) units — these match the Tower View totals (3,912 Available, 693 Disabled)
- The Customer Actions card controls registration rules per typology:
  - "1 Bed Growth Home" — customers can register up to 4 units
  - "2 Bed Growth Home" — customers can register up to 5 units
  - "2 Bed Rise Home" — customers can register up to 4 units
- These typology names match the unit types observed in [[modules/admin-portal/Tower-View|Tower View]]: 1 BHK Growth (323 sq.ft), 2 BHK Growth (485 sq.ft), 2 BHK Rise (621 sq.ft)
- Bulk operations (booking cancellation, registration cancellation) follow a file-upload pattern — download sample, populate, upload, submit
- The "Allow Additional Registrations" toggle governs whether customers who already registered can add more registrations — this relates to the per-quantity registration pricing model

> [!NOTE] Inferred — not confirmed in requirements
> The route `/admin/cms` for Configurations is notable — "CMS" typically stands for Content Management System. This screen may have originally been envisioned as a CMS-like configuration panel, which is separate from the Strapi-based CMS accessed via the "CMS" nav item.

> [!NOTE] Inferred — not confirmed in requirements
> The typology quantities (4, 5, 4) appear to be the maximum number of units a customer can register interest in per typology. This relates to requirements stating "Registration may be free, fixed-price, or per-unit paid depending on project configuration" — the per-unit model is governed by these quantity limits.

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Default — upper section | Tower Configuration and Registration Status cards visible | ![[screenshots/admin-portal/config-page.png]] |
| Full page | All configuration cards visible including Customer Actions and Sales Managers | ![[screenshots/admin-portal/config-full-page.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Registration rule configuration | initial_project_overview.md | ✅ Yes — Registration Status card + Customer Actions card |
| Registration open/close handling | initial_project_overview.md | ✅ Yes — Registration Status bulk upload |
| Inventory control | initial_project_overview.md | ✅ Yes — Unit Status and Unit Cost Update cards |
| Inventory and typology setup | initial_project_overview.md | ✅ Yes — Tower Configuration + Customer Actions typology checkboxes |
| Registration pricing: per quantity | initial_project_overview.md | ✅ Yes — typology quantity limits (4, 5, 4) |
| Allocation setup | initial_project_overview.md | ✅ Partial — tower activation controls allocation availability |
| Financial exception handling | initial_project_overview.md | ⚠️ Partial — Unit Cost Update allows pricing changes |

## Related Screens
- [[modules/admin-portal/Customers|Customers]] — landing page showing registration counts that align with Config stats
- [[modules/admin-portal/Tower-View|Tower View]] — "View Tower" links from Tower Configuration navigate here
- [[modules/admin-portal/Allocation|Allocation]] — allocation campaigns depend on tower activation
- [[modules/admin-portal/Sales-Managers|Sales Managers]] — dedicated Sales Manager management screen (Config also has bulk SM upload)
- [[modules/admin-portal/CMS-Strapi|CMS (Strapi)]] — separate content management system, not to be confused with this `/admin/cms` route
- [[modules/customer-portal/Registration|Customer Registration]] — customer-facing flow governed by these configurations

## BA Notes
> [!WARNING]
> The route `/admin/cms` for the Configurations page creates potential confusion with the separate Strapi-based CMS accessed via the "CMS" nav item. The naming should be clarified to avoid operational confusion.

> [!NOTE]
> The slight discrepancy between Registration Status stats (8,436 active) and Customers page stats (8,432 Registered) suggests the numbers may refresh at different intervals or count differently. The 4-record difference is minor but worth monitoring.

> [!QUESTION]
> What is the expected format for the bulk upload files (Registration Status, Unit Status, etc.)? Are they CSV, Excel, or a custom format? The "Sample File Download" feature provides templates, but the expected schema should be documented.

> [!QUESTION]
> When tower configuration is changed (e.g., a tower is toggled from Active to Inactive), what happens to existing registrations and allocations for units in that tower? Are they preserved, frozen, or cancelled?
