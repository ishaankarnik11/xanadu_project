---
title: End-to-End Customer Journey
tags:
  - journey
  - e2e
  - customer
  - flow
created: 2026-03-10
updated: 2026-03-10
---

# End-to-End Customer Journey

Complete customer flow as observed in the live application (https://uat.xrportal.in/), mapped against the requirements.

---

## Phase 1: Discovery & Login

### Step 1: Arrive at Login
- **URL**: `https://uat.xrportal.in/`
- **Screenshot**: `screenshots/login/login-page.png`
- Customer sees marketing content (project stats, branding) and APPLICANT LOGIN form
- Choose nationality: Indian National / NRI
- Enter mobile number (+91)

### Step 2: OTP Verification
- **Screenshot**: `screenshots/login/otp-entered.png`
- Enter 6-digit OTP received on phone
- 60-second countdown before re-send option

> **Gap**: Requirements mention a public discovery layer (project browsing without login). This was not found at the UAT URL.

---

## Phase 2: Dashboard & Registration Overview

### Step 3: Dashboard Landing
- **URL**: `/home`
- **Screenshot**: `screenshots/customer-portal/dashboard-home.png`
- Welcome message with customer name
- Promotional banners (Rs 10,000 off, Exclusive Benefits)
- Allotment countdown timer
- Registration table showing all sub-registrations with status

### Step 4: Registration Details
- **URL**: `/registration`
- **Screenshot**: `screenshots/customer-portal/registration-clean.png`
- Registration confirmation with unique ID: `GHNG-{10-digit}`
- List of registered typologies with carpet areas
- "Next Steps" visual flow: Registration -> Unit Selection -> Home Confirmation

---

## Phase 3: Allotment & Unit Selection

### Step 5: Allotment Hub
- **URL**: `/allotment`
- **Screenshot**: `screenshots/customer-portal/allotment.png`
- Left panel: list of registrations with Book Now / Booked status
- Center: selected registration with "Select Unit" action
- Right: Floor & Unit Plan, Cost Sheet, Payment Schedule, Pay Now (disabled until booked)
- Countdown: "Confirmation window will close in..."

### Step 6: Unit Selection Grid
- **URL**: `/addunit?rn={registration-number}`
- **Screenshot**: `screenshots/allocation-engine/unit-selection.png`
- Tower selector (Crest: 161 available, Blossom: 3 available)
- Color-coded inventory grid (35 floors x 8 units for Crest)
- Statuses: Selected (green), Available (white), Sold (red), Paying Now (orange), Refuge (gray)
- Click to select, then proceed to payment

---

## Phase 4: Booking & Payment

### Step 7: Payment Schedule
- **URL**: `/paymentschedule?rn={reg}&uid={unit}`
- **Screenshot**: `screenshots/payments/payment-screen.png`
- 15 construction-linked milestones
- First 2 milestones (Registration + Unit Allocation) paid at booking
- Home Confirmation Fees next in sequence
- Remaining milestones tied to construction progress

### Step 8: Transaction Confirmation
- **Screenshot**: `screenshots/payments/transaction-details.png`
- Payment breakdown: Principal, GST, Mode (Mobile Wallet), Status (Paid)
- Transaction reference ID for records

---

## Phase 5: Post-Booking

### Step 9: KYC / Add Applicants
- **Screenshot**: `screenshots/customer-portal/kyc-flow.png`
- "Payment successful!" confirmation
- Add up to 4 applicants (blood relatives only)
- Optional: Additional Car Parking (Rs 5,00,000)
- Each applicant: personal details + document uploads (photograph, PAN, Aadhaar)

### Step 10: Home Loan Application
- **URL**: `/homeloan`
- **Screenshot**: `screenshots/customer-portal/homeloan-new-application.png`
- Two paths: new loan application OR pre-approved loan upload
- New loan: PAN, employment type, income, EMI + 6 document uploads
- Two tabs: Eligibility Check -> Loan Offers & Review

### Step 11: Ongoing Payment Tracking
- Customer returns to Payment Schedule to pay milestones as they become due
- Construction progress triggers new milestone payments

---

## Phase 6: Project Engagement

### Step 12: Project Information
- **URL**: `/project`
- **Screenshot**: `screenshots/customer-portal/project.png`
- 6 videos: location, walkthrough, 1BHK/2BHK planning, connectivity, home loan guide
- Gallery of floor plans
- RERA ID displayed

### Step 13: Work Progress
- **URL**: `/workprogress`
- **Screenshot**: `screenshots/customer-portal/work-progress.png`
- Tower-by-tower construction progress photos
- 7 towers: Crest, Prestige, Triumph, Crown, Horizon, Radiance, Aspire

### Step 14: Feedback & Support
- **Screenshot**: `screenshots/customer-portal/submit-feedback.png`
- Post-call feedback form (7 structured questions)
- Floating support widget available on all screens

---

## Journey Summary

```
Login -> Dashboard -> Registration Review -> Allotment Hub -> Unit Selection
   -> Payment (Registration + Allocation) -> KYC -> Home Loan Application
   -> Milestone Payments (ongoing) -> Project Info & Progress Tracking
   -> Feedback & Support (continuous)
```
