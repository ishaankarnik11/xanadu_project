---
title: Unanswered Questions
tags:
  - questions
  - gaps
  - review
created: 2026-03-10
updated: 2026-03-12
---

# Unanswered Questions

Screens, features, or behaviors found in the live application or in requirements documents that need product/stakeholder clarification. Includes observations from live UAT app, mind dump extractions, and team discussions.

---

## Screens Not in Requirements

### 1. Work Progress (`/workprogress`)
- **Screenshot**: `screenshots/customer-portal/work-progress.png`
- **Description**: Tower-by-tower construction progress photo gallery with 7 tower tabs (Crest, Prestige, Triumph, Crown, Horizon, Radiance, Aspire)
- **Question**: This screen is not mentioned in the raw requirements. Is it a standard feature for all projects? Who manages the photo uploads (Admin? Strapi?)?

### 2. Tower Name Mismatch — 💬 In Discussion (updated 2026-03-12)
- **Observed**: Unit Selection shows towers "Crest" and "Blossom". Work Progress shows "Crest, Prestige, Triumph, Crown, Horizon, Radiance, Aspire".
- **Admin Portal Update (2026-03-12)**: The Tower View at `/admin/towers` shows ALL 18 towers: Crest, Triumph, Crown, Prestige, Horizon, Radiance, Aspire, Blossom, Pinnacle, Fortune, Bright, Grand, Dawn, Aura, Glory, Pride, Grace, Prime. Only 3 are Active (Crest, Crown, Blossom). The mismatch in customer portal is because Unit Selection only shows active towers, while Work Progress shows a different subset.
- **Question**: Why does Work Progress show 7 towers (including inactive ones like Prestige, Triumph, Horizon, Radiance, Aspire) while Unit Selection only shows 3 active towers (Crest, Crown, Blossom)? Are these different development phases or separate buildings within the same project?

---

## Screens Referenced in Requirements but NOT Found in Live App

### 3. Public Project Discovery Layer
- **Requirement**: "A public project discovery layer" that does not require login
- **Observed**: The UAT URL (https://uat.xrportal.in/) goes directly to a login page
- **Question**: Is the public discovery layer at a different URL/subdomain? Is it managed through Strapi?

### 4. Customer Support / Ticket Creation Screen
- **Requirement**: Create new ticket, choose ticket type, raise structured requests (car park, loan callback), view ticket listing
- **Observed**: Only a floating third-party support widget (Freshdesk-style) at bottom-right
- **Question**: Is the structured ticketing system implemented? Is it within the floating widget or a separate screen?

### 5. CP Portal — ✅ Resolved (2026-03-10)
- **Requirement**: Full channel-sales workspace with registration, team management, leads, site visits, commissions, analytics
- **Answer**: The CP Portal is at the same URL (`https://uat-web.xrportal.in/login`) with role-based routing. CP credentials (phone: 9820622438, OTP: 147258) route to the "Growth Channel Partner Portal". The portal has 4 main sections: Home/Dashboard, KYC, JBP, and Leads. See [[modules/cp-portal/README|CP Portal]] for full documentation.
- **Still missing**: 9 of 16 expected screens are not built — see Q16-Q24 below.

### 6. Admin Portal — ✅ Resolved (2026-03-12)
- **Requirement**: Deeply configurable business operations panel with project setup, inventory, allocation config, CP management, analytics
- **Answer**: The Admin Portal is at `https://uat-web.xrportal.in/admin` with phone OTP login (8888888888 / OTP 258369). It has 8 main sections: Customers, Config, Allocation, Towers, JBP Mgmt, Channel Partners, Sales Managers, CMS. The landing page is `/admin/customers` showing 9380 registration records. See [[modules/admin-portal/README|Admin Portal]] for full documentation.
- **Still missing**: Analytics dashboards, payment schedule setup, and CP approval workflow not found — see Q28-Q30 below.

### 7. Notifications Center
- **Requirement**: Not explicitly mentioned but common in such platforms
- **Observed**: A bell icon was not found in the navigation
- **Question**: Is there a notifications center or is communication handled outside the app (SMS/email)?

---

## Behaviors Needing Clarification

### 8. Transaction Amount Discrepancy
- **Observed**: Online Registration milestone shows Total Amount Rs 999 but Transaction Details shows Amount Paid Rs 3,996.00
- **Question**: Why does the paid amount differ from the milestone amount? Does the payment cover multiple unit registrations?

### 9. Registration Fee Structure
- **Observed**: Online Registration fee is Rs 999 per unit sub-registration
- **Question**: The requirements state registration pricing may be "free, fixed, or per quantity." Which model is this project using? Is Rs 999 a flat fee or quantity-based?

### 10. "Paying Now" Unit Status
- **Observed**: The unit selection grid legend includes "Paying Now" (orange) status
- **Question**: What is the timeout for this status? How long can a customer hold a unit in "Paying Now" before it's released?

### 11. Promotional Pop-up Management
- **Observed**: A marketing popup ("6X RESPONSE! Registrations Are Now Closed. Waitlist Open") appears on the Registration page
- **Question**: Is this managed through Strapi CMS? Can it be configured per project/phase?

### 12. Allotment Countdown Timer
- **Observed**: "Confirmation window will close in 1d 12h 12m" countdown on both Home and Allotment pages
- **Question**: What happens when the window closes? Are unconfirmed allocations released? Can the window be extended by admin?

---

## Data/Fields Without Context

### 13. "Refuge (R)" Units — ⏳ Open (updated 2026-03-12)
- **Observed**: Certain floor positions (floors 8, 13, 18, 23, 28, 33 at Unit-4 position) show "REFUGE" instead of a unit number
- **Admin Portal Update (2026-03-12)**: Tower View confirms REFUGE units appear at floors 8, 13, 18, 23, 28, 33 at Unit-4 position (every 5th floor). This is consistent across the tower.
- **Question**: These appear to be fire safety refuge areas. The pattern (every 5th floor) is confirmed. Is this configurable per project or fixed by building code? Can admin modify refuge floor positions?

### 14. Additional Car Parking Pricing
- **Observed**: Additional Car Parking option shown during KYC at Rs 5,00,000
- **Question**: Is this a fixed price or project-configurable? How many car parks can a customer add? The requirements mention car-park requests should ask "number of car parks required."

### 15. NRI Tab on Login
- **Observed**: Login form has an "NRI" tab alongside "Indian National"
- **Question**: What is different in the NRI registration/booking flow? Different document requirements? Different payment methods?

---

## CP Portal — Screens Not Found (from 2026-03-10 CP Portal Exploration)

> [!NOTE]
> The following screens are referenced in requirements but were NOT found in the live CP Portal. They may be unbuilt, gated behind a different permission level, or accessible via a different path.

### 16. CP Organization Setup
- **Requirement**: "organization and team setup" — `initial_project_overview.md`
- **Observed**: No separate organization setup screen found. Firm details are on the KYC page but read-only.
- **Question**: Is organization setup done during initial CP registration (before first login) or is there a separate screen?

### 17. CP Team Management
- **Requirement**: "team management, user invitation and deactivation" — `initial_project_overview.md`
- **Observed**: No team management screen found in the CP portal navigation (Home, KYC, JBP, Leads only).
- **Question**: Is team management an Admin-only function? Can CPs manage their own sub-users/agents?

### 18. CP User Invitation & Deactivation
- **Requirement**: "user invitation and deactivation" — `initial_project_overview.md`
- **Observed**: Not found in CP portal.
- **Question**: Is this part of team management? Is it an Admin-side function?

### 19. CP Project-wise Access / Listing
- **Requirement**: "project-wise access" — `initial_project_overview.md`
- **Observed**: No project listing or selection screen found. The dashboard shows data for what appears to be a single project.
- **Question**: Does project-wise access appear only when a CP has access to multiple projects? Is it hidden in single-project mode?

### 20. CP Site Visit Booking
- **Requirement**: "site-visit booking" — `initial_project_overview.md`
- **Observed**: No site visit booking screen found.
- **Question**: Is site visit booking not yet built, or is it accessible from a different section?

### 21. CP Conversion Tracking (Detailed)
- **Requirement**: "conversion tracking" — `initial_project_overview.md`
- **Observed**: Dashboard stat cards show Sent/Registered/Booking/Cancelled counts but no detailed conversion tracking screen.
- **Question**: Is a detailed conversion tracking screen planned? The stat cards provide summary-level data only.

### 22. CP Commission Visibility
- **Requirement**: "commission visibility" — `initial_project_overview.md`
- **Observed**: No commission screen found.
- **Question**: Is commission tracking not yet built? Does it appear only after a CP has completed bookings?

### 23. CP Withdrawal Requests
- **Requirement**: "withdrawal requests" — `initial_project_overview.md`
- **Observed**: No withdrawal request screen found.
- **Question**: Is this feature not yet built? Related to commission payouts?

### 24. CP Performance Analytics
- **Requirement**: "agent performance analytics, project performance analytics" — `initial_project_overview.md`
- **Observed**: No analytics section found in the CP portal navigation.
- **Question**: Are analytics screens not yet built? Expected as separate screens or integrated into an analytics module?

### 25. CP "Growth Hub" (from JBP Form)
- **Observed**: JBP Entry Form includes a "Growth Hub" Yes/No question (Q13).
- **Question**: What is "Growth Hub"? Is it a physical facility, a program, or a digital resource provided by HOABL to CPs?

### 26. CP KYC Gating
- **Observed**: Dashboard shows "Your KYC is in review" badge. All portal features appear accessible despite pending KYC.
- **Question**: Are any features gated behind KYC approval? Can a CP create leads and submit JBP while KYC is in review?

### 27. CP Brokerage-to-Booking Relationship (JBP Form)
- **Observed**: JBP Form Q1 (Brokerage to be Earned) appears to auto-populate Q2 (Net Booking commitment). Q2 is disabled until Q1 is selected.
- **Question**: What is the formula/mapping between brokerage tier and booking commitment?

---

## Admin Portal — Screens/Features Not Found (from 2026-03-12 Admin Portal Exploration)

> [!NOTE]
> The following capabilities are referenced in requirements but were NOT found in the live Admin Portal. They may be unbuilt, gated behind a different permission level, or accessible via a different URL/tool.

### 28. Admin Portal lacks Analytics Dashboards — ⏳ Open
- **Requirement**: Requirements state admin should have "analytics dashboards" and "analytics access" — `initial_project_overview.md`
- **Observed**: No analytics section found in the admin portal navigation. The 8 sections are: Customers, Config, Allocation, Towers, JBP Mgmt, Channel Partners, Sales Managers, CMS.
- **Question**: Are analytics dashboards planned for a future release, or available via a different tool/URL?

### 29. Admin Portal lacks Payment Schedule Setup — ⏳ Open
- **Requirement**: Requirements state admin should handle "payment schedule setup" and "booking rule config" — `initial_project_overview.md`
- **Observed**: No payment or booking configuration screens found in the admin portal.
- **Question**: Where do admins configure payment schedules and booking rules?

### 30. No CP Approval Workflow — ⏳ Open
- **Requirement**: Requirements mention "CP approval" as admin capability — `initial_project_overview.md`
- **Observed**: Channel Partners page shows CP listing with KYC Status (Pending) but no Approve/Reject buttons.
- **Question**: Is CP approval handled elsewhere, or is it not yet built?

### 31. Bulk Operations via File Upload — ⏳ Open
- **Observed**: Config page shows multiple "Upload File" + "Submit" patterns for Registration Status, Unit Status, Unit Cost Update, Booking Cancellation, Registration Cancellation, and Sales Managers.
- **Question**: What file format is expected? Is there a UI-based alternative for these operations?

### 32. SM Assignment to CPs — ⏳ Open
- **Observed**: Channel Partners table has SM Name, SM Email, SM Mobile columns, all showing "-" (empty).
- **Question**: How are Sales Managers assigned to Channel Partners? Is this done via the Config page's Sales Managers upload, or through a different mechanism?

### 33. "PBT" Unit Status Undefined — ⏳ Open
- **Observed**: Tower View legend includes a "PBT" status alongside Available, Sold, Paying Now, Refuge (R), and Disabled. Tower Crest shows "0 PBT" units.
- **Question**: What does "PBT" stand for? Is it "Pre-Booking Transfer", "Pending Booking Transaction", or something else? Under what conditions does a unit enter PBT status?

### 34. Config Route Naming Confusion — ⏳ Open
- **Observed**: The "Config" nav item routes to `/admin/cms`, while the "CMS" nav item redirects to the external Strapi CMS. This means two different navigation labels both relate to "CMS" — one is the internal config page and the other is the external content management system.
- **Question**: Is this naming intentional? Could cause confusion for admin users navigating between configuration and content management.

---

## Allocation Logic — Naigaon Algorithm (from 2026-03-12 Extraction)

> [!NOTE]
> The following questions arise from the allocation algorithm documented in `mind_dump/Allocation Logic - Naigaon - 16th Sep.pdf`. See [[modules/allocation-engine/Allocation-Logic-Algorithm|Allocation Logic — Naigaon Algorithm]] for full context.

### 35. Conflicting Hold Timers (30 min vs 15 min) — ⏳ Open
- **Source**: Allocation Logic PDF — Case 2 vs Macro Rule 6
- **Observed**: Case 2 states the system holds a unit for **30 minutes** max when a customer doesn't login. Macro Rule 3b/6 states a **dummy customer** takes over after **15 minutes** of inactivity.
- **Question**: Are these two separate timers for different scenarios, or does one supersede the other? Does the 15-min dummy activation occur inside the 30-min hold window?

### 36. Queue Cap — Drop Destination for 11th Customer — ⏳ Open
- **Source**: Allocation Logic PDF — Macro Rule 5
- **Observed**: Max 10 customers per unit queue. The 11th customer is moved to the "next available unit."
- **Question**: When the 11th customer is moved, do they go to the same band they were in, or do they restart from Band 5? Does the drop logic apply, or are they simply placed at the next available unit regardless of band?

### 37. Day 2 Algorithm Mechanics — ⏳ Open
- **Source**: Allocation Logic PDF — Two-Day Allocation Process
- **Observed**: Day 2 is described as "BookMyShow-style first-come-first-served" with no pre-allocation.
- **Question**: Does Day 2 use any of the band/drop/queue logic, or is it purely first-come-first-served? Is there still a queue cap? Are dummy customers still used?

### 38. Band 2+1 Combined Range — ⏳ Open
- **Source**: Allocation Logic PDF — Band Segmentation
- **Observed**: Bands 5, 4, and 3 each cover 7 floors, but Bands 2 and 1 are combined into a single 14-floor band (Floor 01–14).
- **Question**: Why are Bands 1 and 2 combined? Is this because lower floors are less desirable and treated as a single fallback tier, or is it a simplification for this specific project?

### 39. Cross-Typology Drops — ⏳ Open
- **Source**: Allocation Logic PDF — Drop Logic
- **Observed**: The drop logic scans left-to-right across all 8 unit columns, which include both 1 BHK (322 sq ft) and 2 BHK (484–621 sq ft) units.
- **Question**: When a customer drops from a 2 BHK unit, can they land on a 1 BHK unit (or vice versa)? Or does the algorithm respect typology boundaries during drops?

### 40. Admin Manual Assignment vs Fastest-Finger-First — ⏳ Open
- **Source**: Allocation Logic PDF — Admin Access Requirements
- **Observed**: Admin can move a GHNG to a specific unit, but "fastest-finger-first supersedes if customers in line."
- **Question**: If admin assigns GHNG-X to Unit-Y but GHNG-Z is already in the payment flow for Unit-Y, what happens? Does admin assignment fail, queue behind, or override?

---

## SM Physical Allocation & VC Module — Client Inputs Needed (from 2026-03-12 mind dump extraction)

> [!NOTE]
> These questions were extracted from `mind_dump/SM Physical Allocation and VC Module - Feature Summary (1).docx`. They represent open design decisions that need client confirmation before stories can be created. See [[modules/admin-portal/SM-Physical-Allocation-VC-Module|SM Physical Allocation & VC Module]] for full context.

### 41. Customer-level Callback — ⏳ Open
- **Source**: SM Physical Allocation doc — Client Inputs Needed #1
- **Context**: The spec proposes one callback request per customer per project (not per GHNG). A customer with 3 GHNGs would get one callback slot shared across all registrations.
- **Question**: Is customer-level callback acceptable, or should each GHNG have its own callback request?

### 42. Customer-level QR for Physical Event — ⏳ Open
- **Source**: SM Physical Allocation doc — Client Inputs Needed #2
- **Context**: One Attendance QR per customer loads all GHNGs under that customer for the project.
- **Question**: Is customer-level QR acceptable? Or should each GHNG get its own QR?

### 43. Inventory Lock Timing — ⏳ Open
- **Source**: SM Physical Allocation doc — Client Inputs Needed #3
- **Context**: During physical allocation, SM selects units for customers but inventory is NOT locked until "Proceed to Pay". Multiple SMs may temporarily select the same unit.
- **Question**: Is "lock on Proceed to Pay" (not on selection) acceptable? Risk: two SMs select same unit, first to click Proceed to Pay wins.

### 44. Common Pool Typology Restriction — ⏳ Open
- **Source**: SM Physical Allocation doc — Client Inputs Needed #4
- **Context**: If a customer's assigned units are unavailable, SM picks from the Common Pool. Currently proposed as unrestricted (any typology).
- **Question**: Should the Common Pool be unrestricted, or should it respect the customer's registered typology preference?

### 45. Excel Upload Format for Unit Mapping — ⏳ Open
- **Source**: SM Physical Allocation doc — Client Inputs Needed #5
- **Context**: Admin uploads two Excel files for physical events — Assigned Units (GHNG to Unit IDs) and Common Pool (Unit IDs).
- **Question**: Will admin always provide Unit IDs in both Excel files? What is the exact column format?

---

## Offline Payment & Financial Features (from 2026-03-12 mind dump extraction)

### 46. Refund Process Approval Chain — ⏳ Open
- **Source**: Allocation Logic PDF (page 13) — Refund Process (Internal Only)
- **Context**: The PDF describes a 4-stage approval chain for cancellation/refund: Customer → M&SS → Finance → Pre-Audit → Banking. This is more complex than the simple admin cancellation described in the Cancel Registration doc.
- **Question**: Which cancellation/refund flow is current? The simple admin-driven one (Cancel Registration doc) or the 4-stage approval chain (Allocation Logic PDF)? Are both needed for different scenarios?

### 47. LSQ BA2 Reversal Limitation — ⏳ Open
- **Source**: Offline Milestone Payment doc — LSQ Integration section
- **Context**: When an approved offline payment is reversed, the BA2 activity in LeadSquared cannot be cleanly updated because it uses a single appended cumulative field.
- **Question**: Has the HOABL team agreed on how to handle BA2 reversal entries? Should a new appended entry indicate the reversal?

### 48. Dummy Customer Allocation Behavior — ⏳ Open
- **Source**: Allocation Logic PDF — Macro Rules #3b and #6
- **Context**: After 15 minutes of inactivity on an allocated unit, a "dummy customer" takes over and books the unit, pushing real customers to next available.
- **Question**: What exactly is a "dummy customer"? Is it a system-generated booking? Does it count toward sales metrics? Can it be reversed by admin?
