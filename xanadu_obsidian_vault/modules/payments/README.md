---
title: Payments
tags:
  - module
  - payments
  - finance
  - milestones
created: 2026-03-10
updated: 2026-03-10
---

# Payments Module

The payments module handles the entire financial lifecycle of a real-estate booking -- from registration fee through final possession payment.

## Related Screens
- [[modules/payments/payment-schedule|Payment Schedule]] -- milestone-based payment tracker
- [[modules/payments/transaction-details|Transaction Details]] -- individual payment receipts

## Payment Layers (from Requirements)
1. Registration fee payment
2. Booking payment (Unit Allocation fee)
3. Home Confirmation fee
4. Milestone payment schedule mapping
5. Milestone payment collection
6. Offline milestone payment capture
7. Manual admin entries
8. Receipts, invoices, and payment visibility

## Payment Schedule Design
Per requirements, the system distinguishes between:
- **Original Schedule**: Common schedule template applied at booking time
- **Current Schedule**: Booking-specific schedule derived from original
- **Milestone Records**: Individual payment entries tracked against the current schedule

## Supported Payment Modes (Observed)
- Mobile Wallet (observed in transaction details)
- Expected: UPI, Net Banking, Credit/Debit Card (not confirmed from live app)
