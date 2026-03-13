---
title: CMS (Strapi)
type: screen
module: Admin Portal
route: https://manage-uat.xrportal.in/admin/auth/login
status: built
created: 2026-03-12
updated: 2026-03-12
---

# CMS (Strapi)

## Route
External URL: `https://manage-uat.xrportal.in/admin/auth/login`

The "CMS" navigation item in the Admin Portal redirects to this separate Strapi CMS instance. It is **not** an embedded screen within the Admin Portal SPA.

## Screenshot
![[screenshots/admin-portal/cms-strapi-login.png]]

## Purpose
The CMS (Content Management System) layer is a separate Strapi instance used for managing business content and configurable messaging across the platform. It is the system through which admin staff manage registration messages, marketing creatives, public-facing content, and other configurable business messaging that appears throughout the Customer Portal, CP Portal, and public discovery pages. Strapi was chosen to intentionally separate operational content from core application code, allowing non-technical staff to update business content without code deployments.

## Requirements Reference
From `initial_project_overview.md`:
- "Business content configuration through Strapi" — listed under Admin Portal Scope
- "Strapi is being used as a business content and configuration layer"
- Examples: "registration closed message, registration closed creative, public-facing content management, configurable business messaging"
- "This suggests the product is intentionally separating operational content from core application code"

## Functional Description
1. Admin clicks "CMS" in the Admin Portal navigation
2. Browser redirects to `https://manage-uat.xrportal.in/admin/auth/login` — a separate Strapi instance
3. Strapi login page displays Email and Password fields
4. Authentication is **email + password** based — different from the OTP-based login used in the Admin Portal
5. Admin enters Strapi-specific credentials to access the CMS
6. Once logged in, admin can manage:
   - Registration messages (open, closed, waitlist)
   - Marketing creatives and promotional banners
   - Public-facing project content
   - Configurable business messaging
7. Content changes in Strapi are reflected in the customer-facing and CP-facing portals

> [!WARNING]
> Access to the Strapi CMS was blocked during this exploration session. Separate Strapi credentials are required (not the same as Admin Portal OTP credentials). The content management interface has not been documented.

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Strapi login form | Form | Email + Password authentication |
| Email | Text input | Strapi admin email address |
| Password | Password input | Strapi admin password |
| Login button | Button | Authenticates against the Strapi instance |

> [!NOTE] Inferred — not confirmed in requirements
> The Strapi CMS likely contains standard Strapi admin panels: Content Manager, Content-Type Builder, Media Library, and Settings. The specific content types and their structures are unknown until access is granted.

## Business Rules
- The CMS is a **separate application** — it runs on a different subdomain (`manage-uat.xrportal.in`) from the main platform (`uat-web.xrportal.in`)
- Authentication is **email + password** — distinct from the OTP-based mobile authentication used for the Admin Portal, Customer Portal, and CP Portal
- Strapi credentials are separate and independent from the main platform's user credentials
- Content managed in Strapi is consumed by the main platform via API — changes to content in Strapi affect what customers and CPs see
- The CMS is intentionally decoupled from the core application to allow content updates without code deployments
- Known content types managed through Strapi (from requirements and observed platform behavior):
  - Registration closed message (e.g., "6X RESPONSE! Registrations Are Now Closed. Waitlist Open")
  - Registration closed creative (e.g., promotional image on registration page)
  - Public-facing project content
  - Marketing banners (e.g., the promotional banner on login pages)
  - Configurable business messaging

> [!NOTE] Inferred — not confirmed in requirements
> The login page marketing banners observed across all three portals (Customer, CP, Admin) — showing "MEGA ALLOTMENT DAY FOR GROWTH LIST - 2 IS HERE!" — are likely managed through this Strapi CMS instance. This would explain how the same promotional content appears consistently across all entry points.

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Strapi login | Email + Password login form | ![[screenshots/admin-portal/cms-strapi-login.png]] |
| Strapi admin (post-login) | Content management interface | Not captured — requires separate credentials |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Business content configuration through Strapi | initial_project_overview.md | ✅ Yes — Strapi instance deployed and linked from Admin Portal |
| Registration closed message | initial_project_overview.md | ❓ Not verified — Strapi access not available |
| Registration closed creative | initial_project_overview.md | ❓ Not verified — Strapi access not available |
| Public-facing content management | initial_project_overview.md | ❓ Not verified — Strapi access not available |
| Configurable business messaging | initial_project_overview.md | ❓ Not verified — Strapi access not available |
| Separation of content from code | initial_project_overview.md | ✅ Yes — separate Strapi deployment confirms architectural intent |

## Related Screens
- [[modules/admin-portal/Config|Config]] — the `/admin/cms` route (Config) should not be confused with this Strapi CMS
- [[modules/admin-portal/Public-Page-Content|Public Page Content]] — content displayed on public pages is likely sourced from Strapi
- [[modules/admin-portal/Admin-Login|Admin Login]] — marketing banner on login page likely sourced from Strapi
- [[modules/customer-portal/Registration|Customer Registration]] — registration closed message/creative sourced from Strapi

## BA Notes
> [!WARNING]
> The Strapi CMS could not be accessed during this exploration session. Separate credentials (email + password format) are required. A follow-up session with Strapi credentials is needed to document the content types, media library, and configuration options.

> [!WARNING]
> There is a naming collision between the Admin Portal's "Config" page (route: `/admin/cms`) and the "CMS" nav item that links to Strapi. Both use "CMS" in some capacity but serve entirely different purposes. The Config page manages operational settings (towers, units, registrations), while Strapi manages business content (messages, creatives, marketing). This should be flagged for UX review.

> [!NOTE]
> The dual-authentication model (OTP for main platform, email+password for Strapi) means admin users need two separate sets of credentials. This is a usability consideration — a single sign-on (SSO) integration between the main platform and Strapi could streamline the admin experience.

> [!QUESTION]
> What content types are defined in the Strapi CMS? A full inventory of Strapi content types is needed to understand the scope of content management capabilities.

> [!QUESTION]
> Is there a content approval workflow within Strapi, or do content changes go live immediately? The requirements do not mention a content review process.

> [!QUESTION]
> Who has Strapi credentials? Is it the same admin team that uses the main Admin Portal, or a separate content team? This affects operational documentation and access management.
