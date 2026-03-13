---
title: Site Visits
tags:
  - module
  - site-visits
  - assisted-sales
  - booking
created: 2026-03-10
updated: 2026-03-10
---

# Site Visits Module

Site visit management supports the assisted conversion journey, enabling booking, approval, and feedback for property visits.

## Expected Capabilities (from Requirements)
- Site-visit booking
- Approval and status tracking for visits
- Video-call or assisted call workflows
- Feedback submission by both SM and customer after calls

## Observed in Live App
- The **Submit Call Feedback** dialog (see [[modules/customer-portal/submit-feedback|Submit Feedback]]) captures post-call/visit feedback
- Questions about call punctuality ("On time / Late / No-show / Rescheduled") confirm this is a scheduled interaction feature
- No dedicated site-visit booking screen was found in the Customer Portal

## Status
**Partially documented** -- the feedback mechanism is confirmed in the customer portal. The booking and approval workflow likely resides in:
- [[modules/cp-portal/README|CP Portal]] (CP can book site visits for leads)
- [[modules/admin-portal/README|Admin Portal]] (approval and operations)

See [[UNANSWERED-QUESTIONS]] for clarification.
