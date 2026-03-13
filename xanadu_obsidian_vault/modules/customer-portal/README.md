---
title: Customer Portal
tags:
  - module
  - customer-portal
  - cp
created: 2026-03-10
updated: 2026-03-10
---

# Customer Portal

The Customer Portal is the primary interface for end-buyers throughout the entire real-estate purchase lifecycle -- from registration through post-booking servicing.

## Access
- **URL**: https://uat.xrportal.in/
- **Login**: Phone number + OTP verification
- **Tabs**: Indian National / NRI

## Navigation Structure
| Nav Item | Route | Description |
|----------|-------|-------------|
| Home | `/home` | Dashboard with registration overview, banners, countdown timer |
| Registration | `/registration` | Registration confirmation, unit list, next-steps diagram |
| Allotment | `/allotment` | Unit selection and booking status per registration |
| Homeloan | `/homeloan` | Home loan eligibility check and offer review |
| Project | `/project` | Project videos, walkthrough, gallery, RERA info |
| Work Progress | `/workprogress` | Tower-wise construction progress photos |
| Logout | - | Session termination |

## Screens

### [[dashboard-home|Dashboard / Home]]
Primary landing page after login showing welcome message, promotional banners, allotment countdown timer, and a detailed registration table.

### [[registration|Registration]]
Registration confirmation screen showing registration number, date, apartment types with carpet areas, and a "Next Steps" flow diagram (Registration -> Unit Selection -> Home Confirmation).

### [[allotment|Allotment]]
Unit booking interface with left panel listing registrations (Book Now / Booked status), center panel for selected unit actions (Select Unit), and right panel with Floor & Unit Plan, Cost Sheet, Payment Schedule, and Pay Now buttons.

### [[unit-selection|Unit Selection (Add Unit)]]
Full inventory grid showing floor-by-floor unit availability with color coding: Selected (green), Available (white), Sold (red), Paying Now (orange), Refuge (gray). Supports tower switching (Crest, Blossom).

### [[homeloan|Home Loan]]
Two-path entry: "Apply for new loan" or "I have a pre-approved loan". New loan flow includes Loan Eligibility Check tab (personal details + document uploads) and Loan Offers & Review tab.

### [[project|Project Information]]
Project details page for HoABL Naigaon (RERA: P99000080106) with video library (location, walkthrough, 1BHK/2BHK planning, connectivity, home loan guide) and gallery of floor plans.

### [[work-progress|Work Progress]]
Tower-by-tower construction progress with tabs: Crest, Prestige, Triumph, Crown, Horizon, Radiance, Aspire. Each tab shows photo gallery of current construction state.

### [[kyc-add-applicants|KYC / Add Applicants]]
Post-payment screen for adding applicants (up to 4, must be blood relatives). Includes Additional Car Parking option (Rs 5,00,000). Each applicant requires personal details + document uploads.

### [[payment-schedule|Payment Schedule]]
Detailed milestone-based payment schedule table with columns: Milestone, % Due, GST, Base Amount, Total Amount, Total Outstanding, Payment Status, Pay action, Transaction Details.

### [[submit-feedback|Submit Call Feedback]]
7-question structured feedback form covering: overall satisfaction (1-5 stars), query resolution, call punctuality, call quality, next steps clarity, interest level, follow-up call need, plus optional improvement comments.

## Key Observations
- The portal supports multiple registrations per customer under a single account
- Each registration can have multiple units in different states (Booked, Available, Refunded)
- Promotional banners and countdown timers create urgency for allotment closing
- The "Add Units" button allows expanding registration with additional typologies
- Support widget (Freshdesk-style) is available across all screens
