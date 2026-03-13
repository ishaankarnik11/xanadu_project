---
title: Channel Partners
type: screen
module: Admin Portal
route: /admin/channel-partners
status: built
created: 2026-03-12
updated: 2026-03-12
---

# Channel Partners

## Route
`/admin/channel-partners`

## Screenshots
![[screenshots/admin-portal/channel-partners.png]]
![[screenshots/admin-portal/cp-detail-view.png]]
![[screenshots/admin-portal/cp-more-actions.png]]

## Purpose
The Channel Partners screen is the admin's master view for managing all Channel Partners (CPs) in the platform. It provides a searchable, filterable listing of 2,705 Channel Partners with their organizational details, hierarchy relationships, KYC status, and assigned Sales Managers. This is where admin performs CP oversight tasks — viewing CP details, managing the Master/Member hierarchy, and monitoring KYC compliance. Channel Partners are a first-class business channel in the platform, and this screen is the operational nerve center for managing that channel.

## Requirements Reference
From `initial_project_overview.md`:
- "CP approval and view management" — listed as admin capability; this screen fulfills the "view" component
- "CP hierarchy management" — Master CP / Member CP relationships visible and manageable
- "A Master CP cannot be under another CP" — hierarchy rule enforced via "Mark as Master" action
- "A Member CP cannot belong to multiple masters" — Master HV Code column shows the single-parent relationship
- "hierarchy affects visibility, reporting, and ownership" — hierarchy data visible per CP

## Functional Description
1. Admin navigates to `/admin/channel-partners`
2. Page header displays "2705 Channel Partners" — total CP count
3. Top actions bar provides:
   - **Map Master CP (0)** — bulk action for mapping CPs to a Master (disabled when 0 selected)
   - **Reset Filters** — clears all active filters
   - **Refresh** — reloads the CP listing
   - **Search by Phone** — search CPs by phone number
4. The table displays all CPs with columns: Owner Name, Firm Name, HV Code, Master HV Code, Business Region, Pincode, Phone, CP Type, SM Name, SM Email ID, SM Mobile Number, KYC Status, Actions
5. CP Types are displayed as color-coded badges:
   - **Standalone** — independent CP not in any hierarchy
   - **Member CP** — CP that belongs to a Master
   - **Master CP** — CP that manages Member CPs
6. KYC Status: all visible rows show "Pending"
7. Per-row Actions:
   - **Checkbox** — select for bulk operations (e.g., Map Master CP)
   - **Eye icon** — view CP detail in a slide-out panel
   - **More** (three-dot menu) — **Mark as Master** action
8. CP Detail slide-out panel contains:
   - **Basic Information**: HV Code, CP Type, Master HV Code, KYC Status
   - **Firm Details**: Firm Name, Firm Address
   - **Contact Details**: Owner Name, Phone, Alternate Phone, Email, Alternate Email
   - **Additional Details**: Pin Code Office, Business Region, PAN Number, RERA Number
9. Pagination: 10 per page, 271 pages

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Channel Partners count | Header stat | "2705 Channel Partners" |
| Map Master CP | Button | Bulk action to assign selected CPs to a Master; disabled when 0 CPs selected |
| Reset Filters | Button | Clears all active filters |
| Refresh | Button | Reloads the CP listing |
| Search by Phone | Search input | Find CPs by phone number |
| Owner Name | Table column | CP individual owner/contact name |
| Firm Name | Table column | CP firm/organization name |
| HV Code | Table column | Unique CP identifier code |
| Master HV Code | Table column | HV Code of the Master CP (blank for Standalone/Master CPs) |
| Business Region | Table column | Geographic business region |
| Pincode | Table column | Office pincode |
| Phone | Table column | Primary phone number |
| CP Type | Table column | Badge: Standalone (grey), Member CP (blue), Master CP (green) |
| SM Name | Table column | Assigned Sales Manager name |
| SM Email ID | Table column | Assigned Sales Manager email |
| SM Mobile Number | Table column | Assigned Sales Manager phone |
| KYC Status | Table column | Compliance status (Pending, Approved, etc.) |
| Row checkbox | Checkbox | Select for bulk operations |
| Eye icon (View Detail) | Action button | Opens CP detail slide-out panel |
| More menu | Dropdown | Contains "Mark as Master" action |
| Mark as Master | Action | Promotes a CP to Master CP type |
| CP Detail panel | Slide-out panel | Displays full CP information in categorized sections |
| Pagination | Pagination control | 10 per page, 271 pages |

## Business Rules
- **CP Hierarchy** is a key business concept:
  - **Standalone**: Independent CP with no hierarchy relationship
  - **Member CP**: Belongs to exactly one Master CP (referenced by Master HV Code)
  - **Master CP**: Can have multiple Member CPs under them
  - A Master CP cannot be under another CP (enforced — no "Master HV Code" for Master CPs)
  - A Member CP cannot belong to multiple masters (single Master HV Code per Member)
  - Self-mapping is not allowed
- The "Mark as Master" action promotes a Standalone or Member CP to Master CP status — this is a significant business action affecting visibility, reporting, and ownership
- The "Map Master CP" bulk action allows assigning multiple selected CPs to a Master — enforcing the hierarchy rules above
- HV Code is the universal CP identifier used across all admin screens ([[modules/admin-portal/JBP-Management|JBP Management]], [[modules/admin-portal/Customers|Customers]], [[modules/admin-portal/Sales-Managers|Sales Managers]])
- Each CP has an assigned Sales Manager (SM Name, SM Email ID, SM Mobile Number) — confirming the SM-to-CP mapping
- KYC Status tracking is present at the admin level — all visible rows show "Pending" in UAT data
- PAN Number and RERA Number in CP details indicate regulatory compliance requirements for Indian real estate channel partners
- Business Region and Pincode enable geographic segmentation and reporting

> [!NOTE] Inferred — not confirmed in requirements
> The KYC Status showing "Pending" for all visible CPs in UAT data may not reflect production reality. KYC approval is likely an admin-side workflow, possibly triggered from this screen or a separate approval queue.

> [!NOTE] Inferred — not confirmed in requirements
> The SM (Sales Manager) columns in the CP table suggest a direct SM-to-CP mapping — each CP is assigned a specific Sales Manager for relationship management. This mapping is likely set via the Sales Managers configuration in [[modules/admin-portal/Config|Config]] or the [[modules/admin-portal/Sales-Managers|Sales Managers]] screen.

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Default listing | Full CP table with 2,705 records | ![[screenshots/admin-portal/channel-partners.png]] |
| CP Detail view | Slide-out panel with full CP information | ![[screenshots/admin-portal/cp-detail-view.png]] |
| More Actions menu | Three-dot menu with "Mark as Master" | ![[screenshots/admin-portal/cp-more-actions.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| CP approval and view management | initial_project_overview.md | ✅ Yes — full CP listing with detail view |
| CP hierarchy management | initial_project_overview.md | ✅ Yes — Master/Member/Standalone types with hierarchy actions |
| Master CP cannot be under another CP | initial_project_overview.md | ✅ Yes — hierarchy structure enforces this |
| Member CP cannot belong to multiple masters | initial_project_overview.md | ✅ Yes — single Master HV Code per Member |
| Self-mapping not allowed | initial_project_overview.md | ❓ Not verified — UI constraint likely but not tested |
| Hierarchy affects visibility, reporting, and ownership | initial_project_overview.md | ⚠️ Partial — hierarchy data present; downstream effects not verified |

## Related Screens
- [[modules/admin-portal/JBP-Management|JBP Management]] — JBP submissions reference CPs by HV Code
- [[modules/admin-portal/Sales-Managers|Sales Managers]] — SM data visible in CP table; SM-to-CP mapping managed elsewhere
- [[modules/admin-portal/Customers|Customers]] — Growth Partner column references CPs from this listing
- [[modules/admin-portal/Config|Config]] — Sales Managers bulk upload may update SM-to-CP mappings
- [[modules/cp-portal/KYC|CP KYC]] — CP-side KYC submission; admin monitors status from this screen
- [[modules/cp-portal/Dashboard|CP Dashboard]] — the Channel Partner's own view of their data

## BA Notes
> [!NOTE]
> This screen confirms the three-tier CP hierarchy model described in requirements: Standalone, Member CP, and Master CP. The "Mark as Master" action and "Map Master CP" bulk action are the two admin tools for managing this hierarchy.

> [!NOTE]
> The CP detail panel includes RERA Number — this is a regulatory registration number required for real estate agents/brokers under the Real Estate (Regulation and Development) Act, 2016. This confirms the platform's compliance with Indian real estate regulations.

> [!QUESTION]
> Is there a CP approval workflow? The requirements mention "CP approval" but this screen shows viewing and hierarchy management. Where does initial CP approval happen — is it a separate queue, or is KYC approval the effective "approval" step?

> [!QUESTION]
> What is the relationship between "Map Master CP" bulk action and "Mark as Master" per-row action? "Map Master CP" appears to assign selected CPs to a Master, while "Mark as Master" promotes a CP to Master status. Are these the only two hierarchy management actions, or can admin also demote a Master or reassign a Member?

> [!QUESTION]
> How does the SM-to-CP mapping work? Is it a 1:1 or 1:many relationship? Can one Sales Manager be assigned to multiple CPs? The table suggests it is 1:many (SM manages multiple CPs).
