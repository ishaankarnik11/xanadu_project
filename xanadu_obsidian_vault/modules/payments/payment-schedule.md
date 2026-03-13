---
title: Payment Schedule
tags:
  - screen
  - payments
  - milestones
  - finance
created: 2026-03-10
updated: 2026-03-10
---

# Payment Schedule

**Route**: `/paymentschedule?rn={registration-number}&uid={unit-id}`
**Screenshot**: `screenshots/payments/payment-screen.png`

## Purpose
Displays the complete construction-linked milestone payment schedule for a specific unit booking. Customers can view payment status and initiate pending payments.

## Layout

### Header
- Title: "Payment Schedule"
- Back arrow navigation
- **Registration No.**: GHNG-1000008368-A
- **Unit No.**: 3507-Crest: 2 Bed Growth Home

### Payment Table Columns
| Column | Description |
|--------|-------------|
| Milestone | Payment event name and date (if applicable) |
| % Due | Percentage of base price due for this milestone |
| GST | GST amount calculated on the milestone |
| Base Amount | Pre-tax amount for the unit typology |
| Total Amount | Base + GST |
| Total Outstanding | Remaining amount to pay |
| Payment Status | Paid (green check) / Pending (orange clock) |
| Pay | Pay button for pending milestones |
| Transaction Details | View button for completed payments |

### Observed Milestones (for 2 Bed Growth Home, 485 sq.ft.)

| # | Milestone | % Due | GST | Base | Total | Status |
|---|-----------|-------|-----|------|-------|--------|
| 1 | Online Registration (2nd Oct 2025) | - | - | Rs 999 | Rs 999 | Paid |
| 2 | Unit Allocation (2nd Oct 2025) | - | - | Rs 45,000 | Rs 45,000 | Paid |
| 3 | Home Confirmation Fees | 9.90% | Rs 3,229 | Rs 4,44,447 | Rs 4,47,676 | Pending |
| 4 | Stamp Duty & Registration Charges | - | - | Rs 3,76,780 | - | - |
| 5 | 1% TDS (paid to government) | 1% | - | Rs 49,540 | - | - |
| 6 | On 30th day of Booking (5th Nov 2025) | 9.10% | Rs 22,541 | Rs 4,50,814 | Rs 4,73,355 | Pending |
| 7 | On Commencement of Piling Works | 10.00% | Rs 24,770 | Rs 4,95,400 | Rs 5,20,170 | Pending |
| 8 | On Commencement of 4th Floor Slab | 10.00% | Rs 24,770 | Rs 4,95,400 | - | - |
| 9 | On Commencement of 9th Floor Slab | 10.00% | Rs 24,770 | Rs 4,95,400 | - | - |
| 10 | On Commencement of 14th Floor Slab | 10.00% | Rs 24,770 | Rs 4,95,400 | - | - |
| 11 | On Commencement of 19th Floor Slab | 10.00% | Rs 24,770 | Rs 4,95,400 | - | - |
| 12 | On Commencement of 29th Floor Slab | 10.00% | Rs 24,770 | Rs 4,95,400 | - | - |
| 13 | On Commencement of Terrace Slab | 10.00% | Rs 24,770 | Rs 4,95,400 | - | - |
| 14 | On Commencement of Lift Installation | 5.00% | Rs 12,385 | Rs 2,47,700 | - | - |
| 15 | On Intimation of Possession | 5.00% | Rs 34,607 | Rs 6,92,147 | - | - |

### Payment Status Logic
- **Paid**: Green check icon, "View" link for transaction details
- **Pending**: Orange clock icon, "Pay" button (green) available
- **Future**: No status, no pay button, amounts shown but Total/Outstanding blank
- **Stamp Duty / TDS**: Informational rows, paid outside the platform

## Key Business Rules
- Milestones follow a **construction-linked payment plan**
- First 3 milestones are date-driven (registration, allocation, confirmation)
- Remaining milestones are triggered by construction progress
- GST is applied on applicable milestones (not on registration/allocation fees)
- TDS (1%) is paid directly to the government, not through the platform
- Only currently due milestones have active "Pay" buttons
