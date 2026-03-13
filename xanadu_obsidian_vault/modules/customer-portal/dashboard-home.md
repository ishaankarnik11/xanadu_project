---
title: Dashboard / Home
tags:
  - screen
  - customer-portal
  - dashboard
created: 2026-03-10
updated: 2026-03-10
---

# Dashboard / Home

**Route**: `/home`
**Screenshot**: `screenshots/customer-portal/dashboard-home.png`

## Layout

### Top Bar
- GROWTH brand logo (left)
- "THE HOUSE OF ABHINANDAN LODHA" sub-logo
- Scrolling announcement banner: "Mega Growth Allotment Scheme 2025 closes this Sunday, 5th October 2025."

### Welcome Section
- "Welcome, {FirstName} {LastName}" greeting
- **Submit Feedback** button (top-right) -- opens [[submit-feedback|Call Feedback]] dialog

### Promotional Banners (Carousel)
- Banner 1: "Get Rs 10,000 Off Instantly. Enjoy an Additional Discount Upon Pre-Sanction Loan Letter Approval."
- Banner 2: "Unlock Exclusive Benefits. Registration Opens The Door To Priority Access, Offers, And More."

### Allotment Section
- "Details" header
- **Allotment Closing In**: Countdown timer (days : hours : minutes)
- **Add Units** button (green, top-right of section)
- **High Demand! Book Now!** badge (red accent)

### Registration Table
| Column | Description |
|--------|-------------|
| Registration Number | Format: `GHNG-{10-digit}-{letter}` |
| Home Loan | Yes/No indicator |
| Allotted Unit | Unit number, tower name, typology, carpet area |
| Status | Booked (green check), Refunded (gray), Available (green) |
| Process Status | KYC Completed / Complete KYC button / Proceed to Confirm button |
| Payment Schedule | Pay button |

### Observed Registration Statuses
- **Booked**: Unit assigned, shows tower/type details. May need KYC completion.
- **Available**: No unit assigned yet. Shows "Proceed to Confirm" action.
- **Refunded**: Previous registration that was cancelled/refunded. No actions available.

## Actions Available
| Action | Trigger | Navigates To |
|--------|---------|--------------|
| Submit Feedback | Button click | [[submit-feedback]] dialog |
| Add Units | Button click | Add Units flow |
| Complete KYC | Row action | [[kyc-add-applicants]] screen |
| Pay | Row action | [[payment-schedule]] screen |
| Download your Unit Details | Row action (KYC completed) | Document download |
| Proceed to Confirm | Row action (Available) | [[allotment]] / unit confirmation |

## Support Widget
- Floating action button (bottom-right corner) across all screens
- Opens third-party support/chat interface
