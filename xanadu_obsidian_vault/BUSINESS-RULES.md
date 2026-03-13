---
title: Business Rules
tags:
  - business-rules
  - logic
  - requirements
created: 2026-03-10
updated: 2026-03-12
---

# Business Rules

Consolidated business rules from the raw requirements document, cross-referenced with live app observations.

## Registration Rules

| Rule | Source | Verified in App |
|------|--------|----------------|
| Registration captures interest, not actual unit assignment | Requirements | Yes -- registration page shows "Expression of Interest" flow |
| Registration pricing may be free, fixed, or per quantity | Requirements | Partial -- Rs 999 observed (model unclear) |
| Multiple units can be registered under one account | Requirements | Yes -- 8 sub-registrations observed (A through H) |
| Registration may be open or closed per project | Requirements | Yes -- popup shows "Registrations Are Now Closed. Waitlist Open" |

## Allocation Rules

| Rule | Source | Verified |
|------|--------|----------|
| Allocation can be customer-choice or developer-assigned | Requirements | Yes -- "Select Unit" button = customer choice |
| Booking confirmed only after payment within configured window | Requirements | Yes -- countdown timer on allotment page |
| Dynamic allocation shows real-time unit status | Requirements | Yes -- "Paying Now" status in grid |
| Confirmation window has a hard deadline | App observation | Yes -- countdown timer visible |

## CP Portal Rules

| Rule | Source | Verified |
|------|--------|----------|
| CP authentication uses phone + OTP (no email/password) | App observation (CP portal) | Yes — phone + 6-digit OTP login |
| CP portal uses same login URL as customer portal with role-based routing | App observation | Yes — same `/login` URL, different portal experience |
| Each CP gets unique referral link + QR code for customer acquisition | App observation | Yes — link and QR on dashboard |
| CP has two identification codes: HV Code and XR Code | App observation | Yes — displayed on dashboard |
| CP KYC requires PAN Card, GST document, MAHA RERA Certificate | App observation | Yes — upload fields on KYC page |
| CP KYC goes through admin review cycle | App observation | Yes — "Your KYC is in review" status |
| Leads can be created for Indian National and NRI customers | App observation | Yes — radio toggle on dashboard |
| Lead lifecycle: Sent → Registered → (optionally) Refunded | App observation | Yes — status filter options on Leads page |
| JBP operates on time-limited cycles with submit deadlines | App observation | Yes — cycle close date displayed |
| JBP submissions are versioned | App observation | Yes — version column in JBP History |
| JBP edit requests require admin approval | App observation | Yes — admin comment column in Edit Requests |
| JBP edit window is time-limited after approval (CONSUMED status) | App observation | Yes — CONSUMED status observed |

## CP Hierarchy Rules

| Rule | Source | Verified |
|------|--------|----------|
| Master CP cannot be under another CP | Requirements | Yes — Admin Portal Channel Partners page shows CP Type (Master CP, Member CP, Standalone) with Master HV Code mapping |
| Member CP cannot belong to multiple masters | Requirements | Yes — each Member CP row shows exactly one Master HV Code |
| Self-mapping is not allowed | Requirements | Partial — Master CPs have their own HV Code as Master HV Code (self-referencing), but no Member CP maps to itself |
| Hierarchy affects visibility, reporting, ownership | Requirements | Partial — Admin can see hierarchy in Channel Partners; "Map Master CP" button exists for bulk hierarchy assignment |
| CP Types are: Standalone, Member CP, Master CP | Admin Portal observation | Yes — three distinct types with color-coded badges |
| Admin can change CP to Master via "Mark as Master" action | Admin Portal observation | Yes — action available in Channel Partners "more" menu |

## KYC Rules

| Rule | Source | Verified |
|------|--------|----------|
| KYC required to finalize allotment | App observation | Yes -- "Complete KYC: Required to complete the allotment!" |
| Max 4 applicants per unit | App observation | Yes -- shown on KYC screen |
| Applicants must be blood relatives | App observation | Yes -- explicit warning on screen |
| Required documents: photograph, PAN, Aadhaar | App observation | Yes -- form fields observed |

## Payment Rules

| Rule | Source | Verified |
|------|--------|----------|
| Payment schedules are business objects, not static labels | Requirements | Yes -- distinct milestones with % due, GST, amounts |
| Construction-linked milestone payments | App observation | Yes -- 15 milestones observed |
| Multiple payment modes supported | Requirements | Partial -- "Mobile Wallet" observed |
| TDS paid directly to government (not through platform) | App observation | Yes -- informational row in schedule |
| Stamp duty is a separate line item | App observation | Yes -- shown in schedule |

## Support Rules

| Rule | Source | Verified |
|------|--------|----------|
| Support model is operational/workflow-oriented | Requirements | Not verified (no ticket screen found) |
| Car park requests are inventory-backed | Requirements | Partial -- car parking option in KYC (Rs 5,00,000) |
| Support journeys are project-contextual | Requirements | Not verified |

## Admin Portal Rules

| Rule | Source | Verified |
|------|--------|----------|
| Admin authentication uses phone + OTP (same pattern as Customer/CP) | Admin Portal observation | Yes — `/admin` login with phone + OTP |
| Admin portal is at a separate `/admin` URL, not same as Customer/CP login | Admin Portal observation | Yes — `uat-web.xrportal.in/admin` vs `/login` |
| Landing page shows all registration records (9380 records) with summary stats | Admin Portal observation | Yes — Registered: 8432, Inactive: 6, Cancelled: 948, KYC Pending: 54, Confirmed: 36 |
| Tower configuration: 18 towers, only 3 active (Crest, Crown, Blossom) | Admin Portal observation | Yes — Config page toggle controls |
| Bulk operations use CSV file upload pattern (Registration Status, Unit Status, Cancellations) | Admin Portal observation | Yes — "Sample File Download" + "Upload File" + "Submit" pattern |
| Customer Actions Card controls typology availability and quantities | Admin Portal observation | Yes — checkboxes for 1 Bed Growth Home, 2 Bed Growth Home, 2 Bed Rise Home with quantity limits |
| Allocation campaigns are project-scoped with type (Static), time window, and status | Admin Portal observation | Yes — form with Project, Campaign Name, Type, Start/End Time |
| Unit inventory grid shows real-time status: Available, Sold, Paying Now, Refuge, Disabled, PBT | Admin Portal observation | Yes — color-coded grid in Tower View |
| JBP cycles are created and managed by admin with Open/Closed status | Admin Portal observation | Yes — 27 cycles, admin can close open cycles |
| JBP edit requests have reasons: Budget Change, Information Update, Technical Error, Strategy Shift | Admin Portal observation | Yes — 14 edit requests with EXPIRED/CONSUMED statuses |
| Sales Managers have two roles: Sales Manager and Sales Manager Admin | Admin Portal observation | Yes — 16 SMs, role-based distinction |
| CMS content management uses Strapi at a separate subdomain | Admin Portal observation | Yes — `manage-uat.xrportal.in` with email/password auth |

## Multi-Tenancy

| Rule | Source | Verified |
|------|--------|----------|
| Platform supports multiple developers/tenants | Requirements | Partial — Allocation page has Project selector, but only "Xanadu Test Project" exists |
| Projects can coexist with separate rules | Requirements | Partial — project-scoped allocation campaigns confirmed; only one project in UAT |
| Permissions segmented by tenant and project | Requirements | Not verified |
