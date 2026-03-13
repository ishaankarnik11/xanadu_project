---
title: Screen Checklist
tags:
  - checklist
  - screens
  - tracking
created: 2026-03-10
updated: 2026-03-12
---

# Screen Checklist

Master checklist of all screens identified from requirements + live app exploration.
Status: `[x]` = visited & documented, `[ ]` = not visited, `[?]` = found in app but not in requirements

## Login / Auth
- [x] Login page (phone number entry) -- `screenshots/login/login-page.png`
- [x] OTP verification screen -- `screenshots/login/otp-entered.png`

## Customer Portal
- [x] Dashboard / Home (`/home`) -- `screenshots/customer-portal/dashboard-home.png`
- [x] Registration (`/registration`) -- `screenshots/customer-portal/registration-clean.png`
- [x] Allotment (`/allotment`) -- `screenshots/customer-portal/allotment.png`
- [x] Unit Selection / Add Unit (`/addunit`) -- `screenshots/allocation-engine/unit-selection.png`
- [x] Home Loan (`/homeloan`) -- `screenshots/customer-portal/homeloan.png`
- [x] Home Loan - Eligibility Form -- `screenshots/customer-portal/homeloan-new-application.png`
- [x] Home Loan - Offers & Review tab -- `screenshots/customer-portal/homeloan-offers-review.png`
- [x] Project (`/project`) -- `screenshots/customer-portal/project.png`
- [?] Work Progress (`/workprogress`) -- `screenshots/customer-portal/work-progress.png` **NOT IN REQUIREMENTS**
- [x] KYC / Add Applicants -- `screenshots/customer-portal/kyc-flow.png`
- [x] KYC Verify Details form -- `screenshots/customer-portal/kyc-verify-details.png`
- [x] Payment Schedule (`/paymentschedule`) -- `screenshots/payments/payment-screen.png`
- [x] Transaction Details (slide-out) -- `screenshots/payments/transaction-details.png`
- [x] Submit Call Feedback (modal) -- `screenshots/customer-portal/submit-feedback.png`
- [ ] Document Download -- button observed on dashboard, not clicked through
- [ ] Add Units flow -- button observed, not explored
- [ ] Notifications -- not found in navigation

## Public Discovery
- [ ] Public landing page -- NOT FOUND (login page only at root URL)
- [ ] Project listing page -- NOT FOUND
- [ ] Project detail page (pre-login) -- NOT FOUND

## CP Portal (Explored 2026-03-10 — credentials: 9820622438 / OTP 147258)
- [x] CP Login (`/login`) -- `screenshots/cp-portal/login-page.png` (same URL, role-based routing)
- [x] CP OTP Entry -- `screenshots/cp-portal/otp-entry.png`
- [x] CP Dashboard (`/dashboard`) -- `screenshots/cp-portal/dashboard.png`
- [x] CP KYC (`/kyc`) -- `screenshots/cp-portal/kyc.png`
- [x] CP JBP Dashboard (`/jbp`) -- `screenshots/cp-portal/jbp.png`
- [x] CP JBP History tab -- `screenshots/cp-portal/jbp-history.png`
- [x] CP JBP Edit Requests tab -- `screenshots/cp-portal/jbp-edit-requests.png`
- [x] CP JBP Entry Form -- `screenshots/cp-portal/jbp-add-entry.png`
- [x] CP JBP History Detail (modal) -- `screenshots/cp-portal/jbp-history-detail.png`
- [x] CP Leads (`/leads`) -- `screenshots/cp-portal/leads-reload.png`
- [x] CP Leads Status Filter -- `screenshots/cp-portal/leads-status-filter.png`
- [ ] CP Registration form -- NOT FOUND (no "Register" link on login page)
- [ ] Organization setup -- NOT FOUND
- [ ] Team management -- NOT FOUND
- [ ] User invitation -- NOT FOUND
- [ ] Project access / listing -- NOT FOUND (single project view only)
- [ ] Customer pre-fill / assisted registration -- NOT FOUND (lead creation only)
- [ ] Site visit booking -- NOT FOUND
- [ ] Conversion tracking (detailed) -- NOT FOUND (stat cards on dashboard only)
- [ ] Commission visibility -- NOT FOUND
- [ ] Withdrawal requests -- NOT FOUND
- [ ] Agent performance analytics -- NOT FOUND
- [ ] Project performance analytics -- NOT FOUND

## Admin Portal (Explored 2026-03-12)
- [x] Admin Login (`/admin`) -- `screenshots/admin-portal/admin-login.png`
- [x] Customers / Registration Records (`/admin/customers`) -- `screenshots/admin-portal/admin-customers-landing.png`
- [x] Configurations — Tower Config, Bulk Ops (`/admin/cms`) -- `screenshots/admin-portal/config-page.png`
- [x] Allocation Campaign Management (`/admin/allocation`) -- `screenshots/admin-portal/allocation-page.png`
- [x] Tower View / Inventory Grid (`/admin/towers`) -- `screenshots/admin-portal/towers-page.png`
- [x] JBP Management — Cycles/Submissions/Edit Requests (`/admin/jbp-management`) -- `screenshots/admin-portal/jbp-management.png`
- [x] Channel Partners Management (`/admin/channel-partners`) -- `screenshots/admin-portal/channel-partners.png`
- [x] Sales Managers Management (`/admin/sales-managers`) -- `screenshots/admin-portal/sales-managers.png`
- [x] CMS / Strapi (external: manage-uat.xrportal.in) -- `screenshots/admin-portal/cms-strapi-login.png`
- [ ] Analytics dashboards -- NOT FOUND
- [ ] Support operations -- NOT FOUND
- [ ] Financial exception handling -- NOT FOUND
- [ ] Manual payment entry -- NOT FOUND
- [ ] Booking rule config -- NOT FOUND
- [ ] Payment schedule setup -- NOT FOUND
- [ ] CP approval screen (dedicated) -- NOT FOUND (CP listing exists, no approval workflow)
- [ ] Car-park inventory -- NOT FOUND

## Cross-Cutting
- [x] Support widget -- floating button on all screens (third-party)
- [ ] Dedicated support ticket screen -- NOT FOUND
- [ ] Settings / preferences -- NOT FOUND
- [ ] Error / 404 pages -- NOT TESTED

---

## Summary

| Category | Total Screens | Documented | Not Found / Not Built |
|----------|--------------|------------|----------------------|
| Login/Auth | 2 | 2 | 0 |
| Customer Portal | 17 | 15 | 2 |
| Public Discovery | 3 | 0 | 3 |
| CP Portal | 23 | 11 | 12 |
| Admin Portal | 17 | 9 | 8 |
| Cross-Cutting | 4 | 1 | 3 |
| **Total** | **66** | **38** | **28** |
