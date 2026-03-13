---
title: KYC / Add Applicants
tags:
  - screen
  - customer-portal
  - kyc
  - applicants
  - post-booking
created: 2026-03-10
updated: 2026-03-10
---

# KYC / Add Applicants

**Route**: Accessed from Home dashboard via "Complete KYC" button
**Screenshot**: `screenshots/customer-portal/kyc-flow.png`, `screenshots/customer-portal/kyc-verify-details.png`

## Purpose
Post-payment screen where customers confirm applicant details, upload KYC documents, and optionally add co-applicants for the booked unit. This is a prerequisite for allotment completion.

## Layout

### Success Banner
- "Payment successful!" header with confetti animation
- "You're just **one step away** from your dream home. Confirm your Applicant details & Download your Booking form with all the details."

### Unit Context
- Unit details displayed: `{UnitNo} - {TowerName} - {Typology} ({CarpetArea} sq.ft.)`
- Example: "3504 - Triumph - 2 Bed Growth Home (485 sq.ft.)"

### Applicant Table
| Column | Description |
|--------|-------------|
| Applicant | Name of the applicant |
| Relationship | Relationship to primary applicant (Self, Parent, Spouse, Sibling, Child) |
| Action | Verify Details / Delete icons |

### Constraints
- **Max 4 Applicants** allowed per unit
- Applicants can only be **blood relatives** (parents, spouse, siblings, or children)

### Additional Options
- **Additional Car Parking** checkbox: Rs 5,00,000
- This is an add-on option selectable during KYC

### Actions
- **+ Add Applicant** -- opens Add Applicant form
- **Go to Home** -- return to dashboard
- **Confirm** -- finalize applicant details (disabled until all applicants verified)

## Verify Details / Add Applicant Form (Slide-out Panel)

### Personal Details
| Field | Type | Pre-filled |
|-------|------|-----------|
| First Name | Text | Yes (from profile) |
| Last Name | Text | Yes (from profile) |
| Mobile Number | Text (15 chars) | Yes (from login) |
| Email Address | Email | Yes (from profile) |
| Full Current Address | Textarea | Yes (if available) |
| Pincode | Text (6 chars) | Yes (if available) |
| Relationship | Dropdown: Self, Parent, Spouse, Sibling, Child | Yes for primary |

### Document Uploads
| Document | Accepted Formats | Required |
|----------|-----------------|----------|
| Photograph | File upload | Yes |
| PAN Card | File upload + PAN Number text (10 chars, format: ABCDE1234F) | Yes |
| Aadhaar Card (Front) | .png, .jpg, .jpeg | Yes |
| Aadhaar Card (Back) | .png, .jpg, .jpeg | Yes |

### Form Actions
- **Cancel** -- close panel without saving
- **Submit** -- save applicant details

## Business Rules (from Requirements)
- KYC and document collection is a post-booking step
- Car-park requests are inventory-backed (shown here as add-on checkbox)
- KYC completion is required for allotment finalization
