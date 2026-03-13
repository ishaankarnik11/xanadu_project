---
title: Registration
tags:
  - screen
  - customer-portal
  - registration
created: 2026-03-10
updated: 2026-03-10
---

# Registration

**Route**: `/registration`
**Screenshot**: `screenshots/customer-portal/registration-clean.png`

## Purpose
Displays the customer's registration confirmation and summary after successful registration for a project.

## Layout

### Header
- "Congratulations! Your Registration has been recorded successfully."
- Project branding: THE GREAT WESTERN MUMBAI NAIGAON

### Registration Details
- **Unique Registration Number**: `GHNG-1000008368` (format: `GHNG-{10-digit}`)
- **Registration Date/Time**: 02-10-2025 05:44:49 PM
- Copy icon next to registration number for clipboard copy

### Action Buttons
- **Submit Feedback** -- opens [[submit-feedback]] dialog
- **Add Units** -- allows adding more typologies to registration

### Apartment Table
| Column | Description |
|--------|-------------|
| Apartment Type | Name + carpet area (e.g., "1 Bed Growth Home, Carpet Area: 323 sq.ft.") |
| Registration Number | Sub-registration ID (e.g., `GHNG-1000008368-A`) |

### Observed Typologies
| Type | Carpet Area |
|------|-------------|
| 1 Bed Growth Home | 323 sq.ft. |
| 2 Bed Growth Home | 485 sq.ft. |
| 2 Bed Rise Home | 621 sq.ft. |

### Next Steps Diagram (Right Panel)
Visual flow showing three steps:
1. **Step 1**: Online Registration is Done -- Exclusive Growth Privileges Unlocked for You
2. **Step 2**: Choose your preferred unit -- Home Selection Fee: 2 BHK ~Rs 14,000 per unit
3. **Step 3**: Confirm your dream home -- Home Confirmation Fee: 1 BHK ~Rs 7,10,000 onwards, 2 BHK ~Rs 13,65,000 onwards

## Business Rules (from Requirements)
- Registration captures **expression of interest**, not actual unit assignment
- Registration pricing may be free, fixed, or per quantity
- Multiple units can be registered under a single registration number (sub-IDs: A, B, C, etc.)
