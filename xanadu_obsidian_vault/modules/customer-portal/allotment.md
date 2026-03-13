---
title: Allotment
tags:
  - screen
  - customer-portal
  - allotment
  - booking
created: 2026-03-10
updated: 2026-03-10
---

# Allotment

**Route**: `/allotment`
**Screenshot**: `screenshots/customer-portal/allotment.png`

## Purpose
The allotment screen is where customers select and confirm their units. It is the bridge between registration (expression of interest) and booking (confirmed unit assignment).

## Layout

### Header
- Title: "Allotment"
- Confirmation window countdown: "Confirmation window will close in {d}d {h}h {m}m {s}s" (red timer)

### Congratulations Banner
- "Congratulations {FirstName}! You're Eligible to Select Your Growth Home!" (green text)

### Three-Panel Layout

#### Left Panel -- Registration List
Scrollable list of all registrations under the account. Each card shows:
- Status badge: **Book Now** (green with arrow) or **Booked** (green with check)
- Registration sub-number (e.g., `GHNG-1000008368-F`)

#### Center Panel -- Selected Registration Details
- Registration No. display
- **Select Unit** button (green, prominent) for unbooked registrations
- Navigates to [[unit-selection]] inventory grid

#### Right Panel -- Action Buttons (initially disabled)
- **Floor & Unit Plan** -- view floor/unit layout
- **Cost Sheet** -- view pricing breakdown
- **Payment Schedule** -- view milestone payments
- **Pay Now** -- initiate payment

These buttons become active once a unit is selected and confirmed.

## Observed States
| Status | Available Actions |
|--------|-------------------|
| Book Now | Select Unit -> choose from inventory grid |
| Booked | Floor & Unit Plan, Cost Sheet, Payment Schedule, Pay Now |

## Business Rules (from Requirements)
- Allocation can be customer-choice based or developer-assigned
- Booking is confirmed only after payment within the configured window
- The confirmation window has a hard deadline (countdown timer)
