---
title: CP Login
type: screen
module: CP Portal
route: /login
status: built
created: 2026-03-10
updated: 2026-03-10
---

# CP Login

## Route
`/login`

## Screenshot
![[screenshots/cp-portal/login-page.png]]

## Purpose
The CP Login screen is the authentication entry point for Channel Partners (Growth Partners). It uses phone number + OTP authentication. The page title confirms this is the "Growth Channel Partner Portal" — a separate portal from the Customer Portal.

## Requirements Reference
> "CP registration"
> — `raw_requirements/initial_project_overview.md`, Channel Partner journey

## Functional Description
1. CP navigates to `https://uat-web.xrportal.in/login`
2. Page title reads "HoABL | Growth Channel Partner Portal"
3. CP enters their registered mobile number
4. CP clicks "Send OTP"
5. OTP entry screen appears with 6 individual digit inputs
6. CP enters the 6-digit OTP
7. CP clicks "Submit OTP"
8. On success, redirected to `/dashboard`

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Enter Mobile Number | Text input | Phone number field |
| Send OTP | Button | Sends OTP to entered number |
| OTP Input (1-6) | 6 individual text inputs | One digit per field, auto-advance |
| Re-Send OTP | Button (initially disabled) | Becomes enabled after a countdown timer |
| Submit OTP | Button | Validates OTP and logs in |
| Terms & Conditions | Link | Opens T&C page |
| Privacy Policy | Link | Opens privacy policy page |

## Business Rules
- Authentication is phone number + OTP only (no email/password)
- OTP is 6 digits
- Re-Send OTP has a cooldown period (button starts disabled)
- The same URL (`/login`) serves the CP portal — this is role-based routing, not a separate URL

## Data
- Authentication: Phone number + OTP

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Phone entry | Initial state — enter mobile number | ![[screenshots/cp-portal/login-page.png]] |
| OTP entry | After Send OTP — 6-digit OTP input | ![[screenshots/cp-portal/otp-entry.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| CP registration / login | initial_project_overview.md | ✅ Yes |

## Related Screens
- [[Dashboard]] — redirects here after successful login

## BA Notes
> [!NOTE]
> The CP portal and Customer portal appear to share the same login URL (`/login`). The system routes to the appropriate portal based on the phone number / account type. The page title "Growth Channel Partner Portal" confirms this is the CP-specific experience.

> [!NOTE] Inferred — not confirmed in requirements
> There is no visible "Register as CP" link on the login page. CP registration may be handled through a separate process (admin invitation, dedicated registration URL, or offline process).
