---
title: Admin Portal
type: module
module: Admin Portal
created: 2026-03-10
updated: 2026-03-12
tags:
  - module
  - admin-portal
  - operations
  - configuration
---

# Admin Portal

The Admin Portal is the operational nerve center of the HOABL/Xanadu platform. It provides configurable business operations management for projects, registrations, inventory, allocations, channel partners, sales teams, and content.

## Access

- **URL:** `https://uat-web.xrportal.in/admin`
- **Authentication:** Phone + OTP (same OTP-based pattern as Customer and CP portals)
- **Landing page after login:** `/admin/customers` (the Customers / Registration Records screen -- there is no separate dashboard)

## Navigation Structure

The Admin Portal has **8 navigation items** in its sidebar/top nav:

1. **Customers** -- `/admin/customers`
2. **Config** -- `/admin/cms` (Configurations)
3. **Allocation** -- `/admin/allocation`
4. **Towers** -- `/admin/towers`
5. **JBP Mgmt** -- `/admin/jbp-management`
6. **Channel Partners** -- `/admin/channel-partners`
7. **Sales Managers** -- `/admin/sales-managers`
8. **CMS** -- external link to `manage-uat.xrportal.in` (Strapi)

---

## Screens -- Verified from Live Application

The following screens have been confirmed as built and accessible in the live UAT admin portal.

### 1. Admin Login

- **Route:** `/admin`
- **Status:** Built
- **File:** [[modules/admin-portal/Admin-Login|Admin Login]]
- Phone + OTP authentication; redirects to `/admin/customers` after login.

### 2. Customers / Registration Records

- **Route:** `/admin/customers`
- **Status:** Built
- **File:** [[modules/admin-portal/Customers|Customers]]
- The default landing page after login. Displays 9,380 customer registration records with summary stats, filters, and actions (Delete, Assign Unit, Home Loan Approval).

### 3. Configurations

- **Route:** `/admin/cms` (accessed via the "Config" nav item)
- **Status:** Built
- **File:** [[modules/admin-portal/Config|Configurations]]
- A multi-section configuration screen containing:
  - **Tower Config** -- tower/building setup and configuration
  - **Registration Status** -- open/close/waitlist control for registrations
  - **Unit Status** -- unit-level status management
  - **Unit Cost Update** -- pricing and cost configuration for units
  - **Bulk Cancellations** -- batch cancellation operations
  - **Customer Actions Card** -- configurable customer action controls
  - **Sales Managers upload** -- bulk upload of sales manager data

> [!NOTE]
> This single Configurations screen consolidates much of the functionality that was expected to exist as separate screens (Project Setup, Registration Config, Typology Setup, Inventory Management). The actual implementation groups these under one tabbed/sectioned interface at `/admin/cms`.

### 4. Allocation Campaigns

- **Route:** `/admin/allocation`
- **Status:** Built
- **File:** [[modules/admin-portal/Allocation|Allocation]]
- Manages allocation campaigns with project selector, campaign type (Static default), time windows, and campaign list.

### 5. Tower View / Inventory

- **Route:** `/admin/towers`
- **Status:** Built
- **File:** [[modules/admin-portal/Tower-View|Tower View]]
- Visual inventory grid: 18 towers (3 active), 4,708 units total (3,912 available, 103 sold, 693 disabled). Color-coded floor/unit grid with per-unit pricing details.

### 6. JBP Management

- **Route:** `/admin/jbp-management`
- **Status:** Built
- **File:** [[modules/admin-portal/JBP-Management|JBP Management]]
- Joint Business Plan management with three tabs:
  - **Cycle Management** -- 27 cycles (1 OPEN), create/close cycles
  - **Submissions** -- 1,647 versioned CP submissions
  - **Edit Requests** -- 14 edit requests with structured reasons

### 7. Channel Partners

- **Route:** `/admin/channel-partners`
- **Status:** Built
- **File:** [[modules/admin-portal/Channel-Partners|Channel Partners]]
- 2,705 Channel Partners with Master/Member/Standalone hierarchy management, CP detail slide-out, KYC status tracking, and SM assignments.

### 8. Sales Managers

- **Route:** `/admin/sales-managers`
- **Status:** Built
- **File:** [[modules/admin-portal/Sales-Managers|Sales Managers]]
- 16 Sales Managers with two roles (Sales Manager, Sales Manager Admin), Active/Inactive status, and Add/Edit functionality.

### 9. CMS / Strapi

- **URL:** `manage-uat.xrportal.in` (external)
- **Status:** Built (separate application)
- **File:** [[modules/admin-portal/CMS-Strapi|CMS (Strapi)]]
- Separate Strapi instance for business content management. Email+Password auth (not OTP). Manages registration messages, marketing creatives, public content. Access blocked — requires separate Strapi credentials.

---

## Gap Analysis -- Expected but Not Found

The following capabilities were described in `initial_project_overview.md` as admin functions but were **not found as separate screens** in the live admin portal:

| Expected Capability | Source | Finding |
|---------------------|--------|---------|
| Analytics Dashboards | initial_project_overview.md | Not found -- no dashboard or analytics screen exists |
| Support Operations / Workflow Management | initial_project_overview.md | Not found -- no support/ticket management screen |
| Financial Exception Handling | initial_project_overview.md | Not found -- no dedicated exception handling screen |
| Manual Payment Entry | initial_project_overview.md | Not found -- no manual payment entry screen |
| Offline Payment Capture | initial_project_overview.md | Not found -- no offline payment capture screen |
| Home-loan Discount Handling | initial_project_overview.md | Not found -- no discount/home-loan management screen |
| CP Approval Screen | initial_project_overview.md | Not found -- CP listing exists but no approval workflow |
| Booking Rule Configuration | initial_project_overview.md | Not found -- no separate booking rules screen |
| Payment Schedule Setup | initial_project_overview.md | Not found -- no payment schedule configuration screen |

> [!WARNING]
> These capabilities may exist within sub-sections of existing screens (e.g., within the Configurations page), may be planned for future development, or may have been deprioritized. This should be flagged in [[UNANSWERED-QUESTIONS]] for confirmation with the product team.

---

## Superseded Stub Files

The following screen files were created as stubs based on requirements before the live admin portal was explored. They documented **expected** screens that do not exist as described. The actual functionality is either consolidated under different screen names or not yet built.

| Stub File | Original Expected Route | Actual Finding | Superseded By |
|-----------|------------------------|----------------|---------------|
| [[modules/admin-portal/Admin-Dashboard\|Admin Dashboard]] | `/admin/dashboard` | No dashboard exists; landing page is `/admin/customers` | [[modules/admin-portal/README\|Customers / Registration Records]] (screen 2 above) |
| [[modules/admin-portal/Inventory-Management\|Inventory Management]] | `/admin/inventory` | No `/admin/inventory` route; inventory is managed via [[modules/admin-portal/README\|Tower View]] at `/admin/towers` and Tower Config within Configurations at `/admin/cms` | Towers (`/admin/towers`) + Configurations (`/admin/cms`) |
| [[modules/admin-portal/Project-Setup\|Project Setup]] | `/admin/projects` | No `/admin/projects` route; project-level configuration is distributed across the Configurations screen sub-sections (Tower Config, Registration Status, Unit Status, Unit Cost Update) | Configurations (`/admin/cms`) |
| [[modules/admin-portal/Public-Page-Content\|Public Page Content]] | `/admin/content` | No `/admin/content` route; public content is managed via the external Strapi CMS at `manage-uat.xrportal.in` | CMS / Strapi (external) |
| [[modules/admin-portal/Registration-Config\|Registration Config]] | `/admin/registration-config` | No `/admin/registration-config` route; registration open/close is managed via the "Registration Status" section within Configurations at `/admin/cms` | Configurations (`/admin/cms`) -- Registration Status section |
| [[modules/admin-portal/Typology-Setup\|Typology Setup]] | `/admin/typology` | No `/admin/typology` route; typology-related configuration appears to be part of Tower Config or Unit Status within Configurations | Configurations (`/admin/cms`) |

> [!NOTE]
> The stub files above are preserved for historical reference and traceability back to the original requirements. Each stub file should be individually updated with a `> [!WARNING] Superseded` notice pointing to the actual screen that provides the described functionality.

---

## Key Business Rules

1. **No dashboard** -- Admin login lands directly on the Customers/Registration Records page, not a dashboard with metrics or widgets.
2. **Centralized configuration** -- The Configurations screen (`/admin/cms`) consolidates tower setup, registration status, unit status, unit cost, bulk cancellations, customer action cards, and sales manager uploads into a single multi-section interface.
3. **Inventory via Towers** -- Inventory is viewed and managed at the tower level through `/admin/towers`, not through a separate "Inventory Management" screen.
4. **JBP is a first-class module** -- Joint Business Plan management has its own navigation item and dedicated sub-sections, indicating it is a significant operational workflow.
5. **CMS is external** -- Content management uses Strapi as a separate application (`manage-uat.xrportal.in`) with its own credentials, not an embedded admin screen.
6. **Channel Partner management exists but lacks approval workflow** -- The `/admin/channel-partners` screen provides a listing but no dedicated approval/rejection workflow was found.
7. **Sales Managers are managed separately** -- Sales managers have their own dedicated screen and can also be uploaded in bulk via the Configurations page.

---

## Status Summary

| Category | Count | Details |
|----------|-------|---------|
| Screens verified as built | 9 | Login, Customers, Configurations, Allocation, Towers, JBP Mgmt, Channel Partners, Sales Managers, CMS |
| Screens documented in detail | 9 | All 9 screens have full documentation with screenshots, UI elements, business rules, states, and traceability |
| Stub files superseded | 6 | Admin-Dashboard, Inventory-Management, Project-Setup, Public-Page-Content, Registration-Config, Typology-Setup |
| Expected capabilities not found | 9 | Analytics, Support Ops, Financial Exceptions, Manual Payment, Offline Payment, Home-loan Discounts, CP Approval, Booking Rules, Payment Schedules |

**Overall module status:** Fully documented. All 9 Admin Portal screens have been explored in the live UAT application and documented with screenshots, functional descriptions, UI element inventories, business rules, state tables, requirements traceability, and BA notes.

---

## Related

- [[UNANSWERED-QUESTIONS]] -- open questions about admin portal capabilities
- [[01-Screen-Inventory]] -- master screen inventory across all portals
- [[modules/cp-portal/README|CP Portal]] -- Channel Partner portal (managed via admin)
- [[modules/customer-portal/README|Customer Portal]] -- Customer-facing portal (configured via admin)
