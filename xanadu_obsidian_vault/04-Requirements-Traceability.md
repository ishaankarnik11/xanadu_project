---
title: Requirements Traceability Matrix
type: traceability
updated: 2026-03-12
---

# Requirements Traceability Matrix

## CP Portal Requirements

| Requirement | Source | Screen(s) | Status | Notes |
|-------------|--------|-----------|--------|-------|
| CP registration | initial_project_overview.md | [[modules/cp-portal/Login\|CP Login]], [[modules/cp-portal/KYC\|CP KYC]] | ⚠️ Partial | Login built; no separate registration form found |
| Document submission and compliance | initial_project_overview.md | [[modules/cp-portal/KYC\|CP KYC]] | ✅ Implemented | PAN, GST, MAHA RERA upload with review workflow |
| Project-wise access | initial_project_overview.md | — | ❌ Not Found | Single project view only on dashboard |
| Organization and team setup | initial_project_overview.md | — | ❌ Not Found | No separate screen; firm details on KYC (read-only) |
| User invitation and deactivation | initial_project_overview.md | — | ❌ Not Found | |
| JBP planning | initial_project_overview.md | [[modules/cp-portal/JBP-Dashboard\|JBP Dashboard]], [[modules/cp-portal/JBP-Entry-Form\|JBP Entry Form]] | ✅ Implemented | Full cycle management with 14-question form, history, edit requests |
| Lead creation | initial_project_overview.md | [[modules/cp-portal/Dashboard\|CP Dashboard]] | ✅ Implemented | Indian National/NRI lead creation on dashboard |
| Lead tracking | initial_project_overview.md | [[modules/cp-portal/Leads\|Leads]] | ✅ Implemented | Dedicated leads page with status filter and search |
| Registration link and QR-based acquisition | initial_project_overview.md | [[modules/cp-portal/Dashboard\|CP Dashboard]] | ✅ Implemented | Unique referral link + QR code on dashboard |
| Site-visit booking | initial_project_overview.md | — | ❌ Not Found | |
| Customer registration assistance | initial_project_overview.md | [[modules/cp-portal/Dashboard\|CP Dashboard]] | ⚠️ Partial | Lead creation only; no pre-fill/assisted registration form |
| Conversion tracking | initial_project_overview.md | [[modules/cp-portal/Dashboard\|CP Dashboard]] | ⚠️ Partial | Stat cards (Sent/Registered/Booking/Cancelled) only |
| Commission visibility | initial_project_overview.md | — | ❌ Not Found | |
| Withdrawal requests | initial_project_overview.md | — | ❌ Not Found | |
| Agent performance analytics | initial_project_overview.md | — | ❌ Not Found | |
| Project performance analytics | initial_project_overview.md | — | ❌ Not Found | |
| CP hierarchy — Master cannot be under another CP | initial_project_overview.md | — | ❌ Not Found | May be Admin-only function |
| CP hierarchy — Member cannot belong to multiple masters | initial_project_overview.md | — | ❌ Not Found | May be Admin-only function |
| CP hierarchy — Self-mapping not allowed | initial_project_overview.md | — | ❌ Not Found | May be Admin-only function |

### CP Portal Summary

| Status | Count |
|--------|-------|
| ✅ Implemented | 5 |
| ⚠️ Partial | 3 |
| ❌ Not Found | 11 |
| **Total** | **19** |

---

## Admin Portal Requirements

| Requirement | Source | Screen(s) | Status | Notes |
|-------------|--------|-----------|--------|-------|
| Project setup and management | initial_project_overview.md | [[modules/admin-portal/Configurations\|Config page]] (tower config section) | ⚠️ Partial | Tower config and bulk ops present; full project setup workflow not confirmed |
| Registration rule configuration | initial_project_overview.md | [[modules/admin-portal/Configurations\|Config page]] (Registration Status, Customer Actions Card) | ⚠️ Partial | Open/close and actions visible; detailed rule builder not found |
| Allocation setup | initial_project_overview.md | [[modules/admin-portal/Allocation-Campaign\|Allocation Campaign page]] | ✅ Implemented | Campaign management with create/edit workflow |
| Inventory control | initial_project_overview.md | [[modules/admin-portal/Tower-View\|Tower View]] | ✅ Implemented | Grid-based inventory visualisation by tower |
| Payment schedule setup | initial_project_overview.md | — | ❌ Not Found | No dedicated screen for payment schedule configuration |
| CP approval and CP view management | initial_project_overview.md | [[modules/admin-portal/Channel-Partners\|Channel Partners page]] | ⚠️ Partial | CP listing exists; no explicit approval workflow found |
| CP hierarchy management | initial_project_overview.md | [[modules/admin-portal/Channel-Partners\|Channel Partners]] (Map Master CP, Mark as Master) | ✅ Implemented | Master/member mapping with validation rules |
| Content and message management | initial_project_overview.md | [[modules/admin-portal/CMS-Strapi\|CMS / Strapi]] (external) | ✅ Implemented | Separate Strapi instance with its own credentials |
| Analytics access | initial_project_overview.md | — | ❌ Not Found | No analytics dashboards in current build |
| Support workflow management | initial_project_overview.md | — | ❌ Not Found | No support operations screen |
| Financial exception handling | initial_project_overview.md | — | ❌ Not Found | |
| Manual financial entries | initial_project_overview.md | — | ❌ Not Found | No manual payment entry screen |
| Car-park inventory handling | initial_project_overview.md | — | ❌ Not Found | |
| Home-loan discount handling | initial_project_overview.md | — | ❌ Not Found | |

### Admin Portal Summary

| Status | Count |
|--------|-------|
| ✅ Implemented | 4 |
| ⚠️ Partial | 3 |
| ❌ Not Found | 7 |
| **Total** | **14** |

---

## Overall Summary

| Portal | ✅ Implemented | ⚠️ Partial | ❌ Not Found | Total |
|--------|---------------|------------|-------------|-------|
| CP Portal | 5 | 3 | 11 | 19 |
| Admin Portal | 4 | 3 | 7 | 14 |
| **Combined** | **9** | **6** | **18** | **33** |
