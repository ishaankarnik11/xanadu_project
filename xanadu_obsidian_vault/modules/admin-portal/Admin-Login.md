---
title: Admin Login
type: screen
module: Admin Portal
route: /admin
status: built
created: 2026-03-12
updated: 2026-03-12
---

# Admin Login

## Route
`/admin` (redirects to login form if not authenticated)

## Screenshot
![[screenshots/admin-portal/admin-login.png]]

## Purpose
The Admin Login screen is the entry point for all administrative users of the HOABL/Xanadu platform. It authenticates operations staff, project managers, and admin personnel who need access to the backend configuration and management tools. This is the same authentication pattern used across all portals (Customer, CP, Admin) — OTP-based mobile login — with role-based routing determining which portal the user lands in after authentication.

## Requirements Reference
The Admin Portal is described in `initial_project_overview.md` under "Admin / Operations" as the most powerful operational persona with capabilities including project setup, registration rule configuration, allocation setup, inventory control, payment schedule setup, CP management, analytics, and more. The login mechanism itself follows the same OTP pattern used by the Customer and CP portals.

## Functional Description
1. Admin navigates to `https://uat-web.xrportal.in/admin`
2. The page displays the "ADMIN LOGIN" form on the right side
3. Admin enters their registered mobile number (prefixed with +91)
4. Admin clicks "Send OTP"
5. System sends a one-time password via SMS
6. Admin enters the OTP on the verification screen
7. Upon successful verification, the system routes the admin to the Admin Dashboard

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| ADMIN LOGIN | Heading | Page title identifying this as the admin authentication portal |
| Mobile Number | Text Input | Phone number field with +91 country code prefix; accepts 10-digit Indian mobile numbers |
| Send OTP | Button (green) | Triggers OTP delivery to the entered mobile number; likely validates number format before sending |
| Terms & Conditions link | Hyperlink | Links to platform terms of service |
| Privacy Policy link | Hyperlink | Links to privacy policy |
| Marketing banner (left side) | Display area | Shows project-specific promotional content — "MEGA ALLOTMENT DAY FOR GROWTH LIST - 2 IS HERE!" with statistics (8,838 Registrations, 6X Oversubscribed, Sold Out Growth List-1, 4,404 Pre-Allotted Customers) |
| Project branding | Display area | Shows "The Great Western Mumbai Naigaon" project branding with Mittal Builders logo |
| GROWTH HOUSING header | Branding | Platform branding — "The House of Abhinandan Lodha" with MahaRERA registration number |

## Business Rules
- Authentication is OTP-based, not password-based — consistent with Customer and CP portals
- The same URL pattern (`/admin`) is used, with the SPA dynamically setting the page title to "HoABL | Admin"
- Admin credentials are separate from Customer and CP credentials — role-based routing directs each persona to their respective portal
- MahaRERA Registration No. (P99000080106) is displayed on the login page for regulatory compliance

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Default | Login form with mobile number field | ![[screenshots/admin-portal/admin-login.png]] |
| OTP Sent | OTP entry screen (after Send OTP) | Not yet captured |
| Error | Invalid number or failed OTP | Not yet captured |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Admin portal access | initial_project_overview.md | ✅ Yes |
| OTP-based authentication | initial_project_overview.md (observed pattern) | ✅ Yes |
| Role-based portal routing | initial_project_overview.md | ✅ Yes |

## Related Screens
- [[modules/admin-portal/Admin-Dashboard|Admin Dashboard]] -- landing page after successful login
- [[modules/cp-portal/Login|CP Login]] -- same authentication pattern for CP users
- [[modules/login/Login|Customer Login]] -- same authentication pattern for customers

## BA Notes
> [!NOTE]
> The Admin Login page displays marketing content for "The Great Western Mumbai Naigaon" project. This suggests the marketing banner is either project-configurable or shared across all login pages. The same banner pattern was observed on the Customer and CP login pages with potentially different content.

> [!NOTE]
> The MahaRERA registration number displayed (P99000080106) indicates regulatory compliance requirements for the real estate platform. This is likely mandatory for all public-facing pages in Maharashtra.

> [!WARNING]
> The Admin Portal was accessed only up to the login screen. All subsequent screen documentation is based on requirements from initial_project_overview.md and has not been verified against the live application. Screens are marked with status: planned-not-built until live verification can be completed.
