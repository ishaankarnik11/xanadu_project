---
title: Xanadu Documentation Index
tags:
  - index
  - navigation
created: 2026-03-10
updated: 2026-03-12
---

# Xanadu / HOABL Documentation Index

## Quick Links
- [[SCREEN-CHECKLIST]] - Master screen inventory (27+ of 68 screens documented)
- [[UNANSWERED-QUESTIONS]] - 32 items (5 resolved, 27 open/in discussion)
- [[BUSINESS-RULES]] - Consolidated business logic cross-referenced with app
- [[PERSONAS]] - User roles and journeys
- [[E2E-CUSTOMER-JOURNEY]] - End-to-end customer flow with screenshots

## Modules

### Documented from Live App

#### [[modules/customer-portal/README|Customer Portal]]
Customer journey from registration through post-booking. **15 screens documented.**
- [[modules/customer-portal/dashboard-home|Dashboard / Home]]
- [[modules/customer-portal/registration|Registration]]
- [[modules/customer-portal/allotment|Allotment]]
- [[modules/customer-portal/homeloan|Home Loan]]
- [[modules/customer-portal/project|Project Information]]
- [[modules/customer-portal/work-progress|Work Progress]]
- [[modules/customer-portal/kyc-add-applicants|KYC / Add Applicants]]
- [[modules/customer-portal/submit-feedback|Submit Call Feedback]]

#### [[modules/allocation-engine/README|Allocation Engine]]
Unit allocation modes, inventory grid, and booking logic.
- [[modules/allocation-engine/unit-selection|Unit Selection Grid]]

#### [[modules/payments/README|Payments]]
Registration, booking, and milestone payment flows.
- [[modules/payments/payment-schedule|Payment Schedule]]
- [[modules/payments/transaction-details|Transaction Details]]

#### [[modules/post-booking/README|Post-Booking]]
KYC, home-loan, milestone tracking, and document management.

### Documented from Requirements Only (not yet explored in live app)

#### [[modules/public-discovery/README|Public Discovery]]
Public-facing project pages and discovery layer. Login page documented.

#### [[modules/cp-portal/README|CP Portal]]
Channel Partner workspace. **Requires CP credentials.**

#### [[modules/admin-portal/README|Admin Portal]]
Operations control center. **9 screens documented from live app (2026-03-12).**
- [[modules/admin-portal/Admin-Login|Admin Login]]
- [[modules/admin-portal/Customers|Customers / Registration Records]]
- [[modules/admin-portal/Config|Configurations]]
- [[modules/admin-portal/Allocation|Allocation Campaigns]]
- [[modules/admin-portal/Tower-View|Tower View / Inventory]]
- [[modules/admin-portal/JBP-Management|JBP Management]]
- [[modules/admin-portal/Channel-Partners|Channel Partners]]
- [[modules/admin-portal/Sales-Managers|Sales Managers]]
- [[modules/admin-portal/CMS-Strapi|CMS / Strapi]]

#### [[modules/support-ticketing/README|Support / Ticketing]]
Customer support workflows. Floating widget observed.

#### [[modules/analytics/README|Analytics]]
Reporting dashboards for Admin and CP portals.

#### [[modules/site-visits/README|Site Visits]]
Site visit booking, approval, and feedback. Feedback form documented.

#### [[modules/cp-hierarchy/README|CP Hierarchy]]
Channel Partner organizational structure and rules.

## Personas
See [[PERSONAS]] for detailed role descriptions and journeys.
- **Customer** - End buyer (documented from live app)
- **Channel Partner (CP)** - Sales channel (requirements only)
- **Sales Manager (SM)** - Internal sales (requirements only)
- **Admin / Operations** - Platform operators (requirements only)
- **Developer / Tenant** - Business entity (requirements only)

## Wireframes
All proposed/target-state wireframes: [[wireframes/_index|Wireframes Index]]
- Organized by module under `wireframes/{module-name}/`
- Separate from screenshots (which capture current UAT state)

## Stories
JIRA-ready story backlog: [[stories/_backlog|Story Backlog]]
- Organized by epic under `stories/{EPIC-ID}/`
- Every story must have full AC, business rules, and UI references before `ready` status

## Screenshots
All screenshots saved to `screenshots/` organized by module:
- `screenshots/login/` - Login and OTP screens
- `screenshots/customer-portal/` - All customer portal screens
- `screenshots/allocation-engine/` - Unit selection grid
- `screenshots/payments/` - Payment schedule and transaction details
- `screenshots/support-ticketing/` - Support widget
- `screenshots/admin-portal/` - All admin portal screens (26 screenshots)
- `screenshots/cp-portal/` - All CP portal screens
