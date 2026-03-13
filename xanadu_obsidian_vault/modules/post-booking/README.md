---
title: Post-Booking
tags:
  - module
  - post-booking
  - kyc
  - homeloan
  - documents
created: 2026-03-10
updated: 2026-03-10
---

# Post-Booking Module

Once a unit is booked, the system continues supporting the customer through several post-booking workflows.

## Post-Booking Journey (from Requirements)
1. **KYC and Document Collection** -- [[modules/customer-portal/kyc-add-applicants|KYC / Add Applicants]]
2. **Allotment and Agreement** -- related steps (not fully observed in UAT)
3. **Home Loan Initiation** -- [[modules/customer-portal/homeloan|Home Loan]]
4. **Milestone Payment Tracking** -- [[modules/payments/payment-schedule|Payment Schedule]]
5. **Document Download** -- "Download your Unit Details" action on dashboard
6. **Issue Logging and Support** -- [[modules/support-ticketing/README|Support Ticketing]]

## Key Screens
| Screen | Status | Notes |
|--------|--------|-------|
| KYC / Add Applicants | Documented | Accessed via "Complete KYC" from dashboard |
| Home Loan Application | Documented | Two paths: new loan vs pre-approved |
| Payment Schedule | Documented | 15 construction-linked milestones observed |
| Document Download | Partially Observed | "Download your Unit Details" button on dashboard (KYC-completed units) |
| Support/Ticketing | Not Fully Explored | Widget visible, no dedicated screen found |

## Business Rules
- The product continues into post-booking customer servicing (not limited to pre-booking)
- KYC completion is required to finalize allotment
- Home loan can be initiated at any point post-booking
- Payment milestones unlock based on construction progress
