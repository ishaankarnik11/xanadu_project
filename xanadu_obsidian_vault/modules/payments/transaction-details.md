---
title: Transaction Details
tags:
  - screen
  - payments
  - transaction
  - receipt
created: 2026-03-10
updated: 2026-03-10
---

# Transaction Details

**Route**: Slide-out panel from [[payment-schedule]] "View" action
**Screenshot**: `screenshots/payments/transaction-details.png`

## Purpose
Displays detailed breakdown of a completed payment for a specific milestone, including payment method and transaction reference.

## Layout (Slide-out Panel)

### Summary Section
| Field | Example |
|-------|---------|
| Principal Amount | Rs 999 |
| GST | - |
| Total Amount | Rs 999 |
| Outstanding Amount to Pay | Rs 0 (green highlight) |

### Payment Breakdown Table
| Column | Description |
|--------|-------------|
| Payment Breakdown | Label + Transaction Reference ID (e.g., "Full Payment S251002074BXVG") |
| Type | Principal / GST |
| Amount Paid | Actual amount charged |
| Mode | Payment method (Mobile Wallet, UPI, etc.) |
| Status | Paid (green check) |

## Observed Data
- Transaction: Full Payment S251002074BXVG
- Type: Principal
- Amount: Rs 3,996.00
- Mode: Mobile Wallet
- Status: Paid

## Notes
- The amount paid (Rs 3,996) differs from the milestone amount (Rs 999) -- this suggests the payment may have covered multiple units or included additional charges
- Transaction reference follows pattern: `S{date}{alphanumeric}`
