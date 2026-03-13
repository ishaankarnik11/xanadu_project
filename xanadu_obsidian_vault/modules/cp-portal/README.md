---
title: CP Portal
type: module
module: CP Portal
tags:
  - module
  - cp-portal
  - channel-partner
  - sales
created: 2026-03-10
updated: 2026-03-10
---

# CP (Channel Partner) Portal

The CP Portal — branded as "Growth Channel Partner Portal" — is a full channel-sales workspace for Channel Partners (Growth Partners). It provides KYC compliance, business planning (JBP), lead management, and customer tracking capabilities.

## Access
- **URL:** `https://uat-web.xrportal.in/login` (same URL as Customer Portal — role-based routing)
- **Authentication:** Phone number + OTP
- **Test credentials:** Phone: 9820622438, OTP: 147258
- **Firm:** sudha solutions (Growth Partner Owner: ishaan karnik)

## Screens in This Module

### Authentication
- [[Login]] — Phone + OTP login (shared URL, role-based routing)

### Home
- [[Dashboard]] — Welcome, stats (Sent/Registered/Booking/Cancelled), referral link, QR code, lead creation, customer table

### Compliance
- [[KYC]] — Firm details, contact details, KYC document upload (PAN, GST, MAHA RERA)

### Planning
- [[JBP Dashboard]] — JBP cycle management with Current Entry, History, and Edit Requests tabs
- [[JBP Entry Form]] — 14-question business plan form (brokerage, bookings, manpower, activities, investment, resources)

### Sales
- [[Leads]] — Lead listing with Status filter (Sent/Registered/Refunded), search, resend notification, copy link

## Key Business Rules
- CP authentication uses phone + OTP (no email/password)
- KYC is mandatory — status shown prominently on dashboard (Not Submitted / In Review / Approved)
- Each CP gets a unique referral link and QR code for customer acquisition
- CP has two identification codes: HV Code and XR Code
- JBP operates on time-limited cycles with submit deadlines
- JBP edit requests require admin approval with time-limited windows
- Leads follow lifecycle: Sent → Registered → (optionally) Refunded
- CP hierarchy rules apply (Master/Member structure per requirements)

## CP Hierarchy Rules (from Requirements)
- A Master CP cannot be under another CP
- A Member CP cannot belong to multiple masters
- Self-mapping is not allowed
- Hierarchy affects visibility, reporting, and ownership

> [!NOTE] Inferred — not confirmed in requirements
> Hierarchy management screens were not found in the CP portal. This may be an Admin-only function.

## Requirements References
- `raw_requirements/initial_project_overview.md` — CP Portal Scope, Channel Partner persona, CP Hierarchy

## Status

| Category | Total Expected | Built | Not Found |
|----------|---------------|-------|-----------|
| Authentication | 1 | 1 | 0 |
| Dashboard & Home | 1 | 1 | 0 |
| KYC / Compliance | 1 | 1 | 0 |
| JBP Planning | 2 | 2 | 0 |
| Lead Management | 2 | 2 | 0 |
| Organization/Team | 3 | 0 | 3 |
| Site Visits | 1 | 0 | 1 |
| Financial (Commission/Withdrawal) | 3 | 0 | 3 |
| Analytics | 2 | 0 | 2 |
| **Total** | **16** | **7** | **9** |

### Screens Expected but NOT Found in Live App
- [ ] Organization setup (separate screen)
- [ ] Team management
- [ ] User invitation and deactivation
- [ ] Project-wise access / listing
- [ ] Site visit booking
- [ ] Conversion tracking (dedicated screen — partial data on Dashboard stat cards)
- [ ] Commission visibility
- [ ] Withdrawal requests
- [ ] Agent performance analytics
- [ ] Project performance analytics

> [!WARNING]
> 9 out of 16 expected screens are not yet built or accessible. These are documented in [[UNANSWERED-QUESTIONS]].
