---
title: Personas
tags:
  - personas
  - users
  - roles
created: 2026-03-10
updated: 2026-03-12
---

# Personas

## 1. Customer
**Portal**: [[modules/customer-portal/README|Customer Portal]]
**Login**: Phone + OTP at https://uat.xrportal.in/

The customer journey (observed in live app):
1. Discover project (pre-login -- not observed in UAT)
2. Login via phone + OTP
3. View dashboard with registration overview
4. Browse registration details and next steps
5. During allocation: select preferred unit from inventory grid
6. Complete booking payment (Home Selection Fee)
7. Complete KYC (personal details + document upload)
8. Apply for home loan (eligibility check + document upload)
9. Track milestone payments throughout construction
10. View project information and construction progress
11. Submit feedback after assisted calls

## 2. Channel Partner (CP)
**Portal**: [[modules/cp-portal/README|CP Portal]]
**Login**: Phone + OTP at https://uat-web.xrportal.in/login (same URL, role-based routing)

Expected journey:
- CP registration and compliance
- Team and user management
- Lead creation and tracking
- Customer registration assistance
- Site-visit booking
- Commission tracking and withdrawal
- Performance analytics

## 3. Sales Manager (SM) / Team Lead
**Portal**: Not identified in live app
Expected involvement:
- Assisted conversion (video calls, site visits)
- Customer follow-ups
- Feedback capture (observed via Submit Feedback form)

## 4. Admin / Operations
**Portal**: [[modules/admin-portal/README|Admin Portal]]
**Login**: Phone + OTP at https://uat-web.xrportal.in/admin

The admin journey (observed in live app on 2026-03-12):
1. Login via phone + OTP at `/admin`
2. Land on Customers page with registration records overview (9380 records)
3. View summary stats: Registered, Inactive, Cancelled, KYC Pending, Confirmed, Active Towers
4. Manage individual registrations (Assign Unit, Home Loan Approval actions)
5. Configure tower Active/Inactive status, bulk upload registration/unit status changes
6. Create and manage Allocation Campaigns (project-scoped, with type and time window)
7. View Tower inventory grid — unit-level status across 18 towers, 4708 units
8. Manage JBP cycles — create, close cycles; review CP submissions and edit requests
9. View and manage 2705 Channel Partners — hierarchy (Master/Member/Standalone), detail view, Mark as Master
10. Manage 16 Sales Managers — add, edit, activate/deactivate, two roles (SM, SM Admin)
11. Access CMS/Strapi at separate subdomain for content management

**Not yet built (from requirements):**
- Analytics dashboards
- Support operations / ticket management
- Financial exception handling
- Manual/offline payment entry
- Payment schedule setup
- Booking rule configuration
- CP approval workflow (listing exists, no approve/reject)

## 5. Developer / Tenant
**Concept**: Business entity owning projects on the platform
- Multiple developers supportable
- Each with own branding, rules, content
- White-label ready architecture
