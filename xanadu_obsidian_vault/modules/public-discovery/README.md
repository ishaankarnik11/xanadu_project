---
title: Public Discovery
tags:
  - module
  - public
  - landing-page
  - discovery
created: 2026-03-10
updated: 2026-03-10
---

# Public Discovery Module

The public discovery layer is the entry point for customers who have not yet logged in. It enables project browsing and initial interest capture.

## Observed Screens

### Login Page
**Route**: `/` (root)
**Screenshot**: `screenshots/login/login-page.png`

#### Layout
- **Left section**: Marketing content
  - GROWTH brand logo + "THE HOUSE OF ABHINANDAN LODHA" + partner logos
  - "MEGA ALLOTMENT DAY FOR GROWTH LIST - 2 IS HERE!"
  - Statistics: 8,838 Registrations, 6X Oversubscribed, Sold Out Growth List - 1
  - 4,404 Pre-Allotted Customers in Growth List - 2
  - "First Come, First Served Basis For All Bookings"
  - Project branding: THE GREAT WESTERN MUMBAI NAIGAON
  - Footer: "The House of Abhinandan Lodha was established in 2020..."

- **Right section**: APPLICANT LOGIN form
  - Nationality tabs: **Indian National** / **NRI**
  - Mobile Number input (+91 prefix, 10-digit, tel type)
  - Terms & Conditions and Privacy Policy links
  - **Send OTP** button

### OTP Verification
**Screenshot**: `screenshots/login/otp-entered.png`

- 6-digit OTP input (individual digit fields)
- Countdown timer for resend
- **Re-Send OTP** button (disabled during countdown)
- **Verify OTP** button
- Success toast: "OTP sent successfully!"

## Expected but Not Observed (from Requirements)
The requirements mention a **public project discovery layer** that does not require login:
- Public landing page for project details
- Project listing across multiple projects
- Typology/unit information visible pre-login

These were not accessible from the UAT URL provided (which goes directly to login). They may:
- Exist at a different URL or subdomain
- Be managed through Strapi CMS
- Be under separate deployment

See [[UNANSWERED-QUESTIONS]] for clarification items.
