---
title: CP Dashboard
type: screen
module: CP Portal
route: /dashboard
status: built
created: 2026-03-10
updated: 2026-03-10
---

# CP Dashboard

## Route
`/dashboard`

## Screenshot
![[screenshots/cp-portal/dashboard.png]]

## Purpose
The CP Dashboard is the home screen for Channel Partners (Growth Partners). It provides a consolidated view of the partner's performance metrics, referral tools, lead creation, and customer tracking. This is the first screen a CP sees after login.

## Requirements Reference
> "CP registration, organization and team setup, user invitation and deactivation, project-wise access, customer pre-fill and assisted registration, JBP planning, lead tracking, site-visit booking, campaign links and QR generation, conversion tracking, commission visibility, withdrawal requests, agent and project performance analytics"
> — `raw_requirements/initial_project_overview.md`, CP Portal Scope

## Functional Description
1. CP logs in via phone number + OTP at `/login`
2. Dashboard loads showing a welcome banner with the firm name ("sudha solutions")
3. A KYC status badge appears top-right ("Your KYC is in review")
4. Top banner shows an announcement: "Growth Partner registration starts from 5th August'2026"
5. Four stat cards display key metrics: Sent, No. of Registered Unit, No. of Booking, Cancelled Unit
6. A referral section displays a unique referral link, HV Code, XR Code, and a downloadable QR code
7. A "Create New Lead" form allows the CP to enter a customer's mobile number (Indian National or NRI)
8. A "Customers" table lists referred customers with search and status filter capabilities

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Welcome banner | Text | Displays firm name in green |
| KYC status badge | Badge | Shows "Your KYC is in review" with warning icon |
| Announcement bar | Banner | Green bar at top: "Growth Partner registration starts from 5th August'2026" |
| Sent | Stat card | Count of leads sent — currently shows 1 |
| No. of Registered Unit | Stat card | Count of registered units — currently shows 0 |
| No. of Booking | Stat card | Count of bookings — currently shows 0 |
| Cancelled Unit | Stat card | Count of cancelled units — currently shows 0 |
| Referral Link | Text + Copy button | `https://uat.xrportal.in/ref/{hash}` with "Copy link" button |
| HV Code | Text | `HV00025887` — displayed in green |
| XR Code | Text | `XRXXXXXX` — displayed in green |
| QR Code | Image + Button | Scannable QR code with "Download QR Code" button |
| Indian National / NRI | Radio buttons | Toggle between Indian National (default) and NRI lead types |
| Customer Mobile Number | Text input | `+91` prefix, placeholder "Enter Mobile Number", required field |
| Create Lead | Button | Green CTA button to submit the lead |
| Search Customer | Text input | Search field with magnifying glass icon for filtering customers |
| Status filter | Filter icon | Column filter on the Status column in Customers table |
| Customers table | Table | Columns: S.No, Applicant Name, Applicant Number, Registration Number, Registration Date, Status |

## Business Rules
- Each CP is assigned a unique referral link and QR code for lead acquisition
- CP has two identification codes: HV Code and XR Code
- Leads can be created for both Indian National and NRI customers
- The Customers table tracks the entire lifecycle from lead sent to registration to booking
- KYC status is prominently displayed and appears to gate certain features

## Data
- Entities displayed: CP profile, leads, customers, referral link, QR code
- Stat metrics: Sent count, Registered Units, Bookings, Cancelled Units

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Default | Dashboard with stats, referral tools, empty customers table | ![[screenshots/cp-portal/dashboard.png]] |
| Full page | Complete view including all sections | ![[screenshots/cp-portal/dashboard-full.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| CP Dashboard | initial_project_overview.md | ✅ Yes |
| Campaign links and QR generation | initial_project_overview.md | ✅ Yes |
| Lead creation | initial_project_overview.md | ✅ Yes |
| Lead tracking / listing | initial_project_overview.md | ✅ Yes (Customers table) |
| Customer pre-fill / assisted registration | initial_project_overview.md | ⚠️ Partial (lead creation only, no pre-fill form) |
| Conversion tracking | initial_project_overview.md | ⚠️ Partial (stat cards only, no detailed conversion view) |

## Related Screens
- [[KYC]] — KYC status badge links to KYC completion
- [[Leads]] — "Sent" stat and Customers table relate to lead tracking
- [[JBP Dashboard]] — Accessible from sidebar navigation

## BA Notes
> [!NOTE]
> The dashboard uses the term "Growth Partner" rather than "Channel Partner" throughout the UI. The brand name is "Growth" per the logo. Requirements use "CP" / "Channel Partner" — this is a branding choice, not a functional difference.

> [!NOTE] Inferred — not confirmed in requirements
> The stat cards (Sent, Registered, Booking, Cancelled) appear to track lead-to-conversion funnel stages. The "Cancelled Unit" metric suggests units can be cancelled after booking — this cancellation flow is not detailed in requirements.

> [!WARNING]
> The Customers table shows "No data" with this test account. The table columns (Applicant Name, Applicant Number, Registration Number, Registration Date, Status) suggest it tracks customers who have registered through this CP's referral link, not just leads.
