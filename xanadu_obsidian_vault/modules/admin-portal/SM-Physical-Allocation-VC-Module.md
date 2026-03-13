---
title: "SM Physical Allocation & VC Module — Feature Summary"
type: requirements-extraction
module: admin-portal
source: "mind_dump/SM Physical Allocation and VC Module - Feature Summary (1).docx"
status: extracted
created: 2026-03-12
updated: 2026-03-12
---

# SM Physical Allocation & VC Module — Feature Summary

## Purpose

This document captures the complete feature summary for the **SM Physical Allocation + Video Call (VC) Module** as extracted from the source mind-dump document. The module spans three personas — Customer, Sales Manager (SM), and Admin — and covers the end-to-end journey from customer registration and GHNG generation through sales coordination (video calls, callback scheduling) to physical allocation events (venue QR scanning, unit selection, payment, and booking). This is one of the most operationally critical modules in the Xanadu/HOABL platform, directly governing how customers convert from registered interest to confirmed unit bookings.

## Scope Boundary

- **In scope:** Sales Coordination (VC workflow) + Allocation Coordination (physical event booking)
- **Out of scope:** General support tickets (OS Ticket system)
- Customer-side "support" within this module means **only** the sales callback request — not a general helpdesk

---

## Customer Features

### Registration & GHNG Generation

- Customer pays ₹999 and receives a **GHNG** (one GHNG per registration)
- After the first registration in a project, the customer is assigned **one Sales Manager (SM)** for that project
- All of a customer's GHNGs within the same project are mapped to the **same SM**

### Request Callback (Sales Assistance)

- A **"Request Callback"** button is available on the home and registration screens
- Customer selects a preferred date, time, and an optional note
- Only **one callback request per customer+project level** is allowed (not per GHNG)
- WhatsApp and email notifications are sent for scheduling and rescheduling events

### Video Call Participation & Feedback

- Customer receives a **system-generated VC link**
- Customer can join from the link (optionally embedded in the portal)
- A **feedback form** is presented after the VC ends
- **Multiple VC rounds** are supported per customer

### Physical Allocation Event Access (QR)

- Customer can view and download an **Attendance QR** only after Admin publishes the event
- The QR link is sent via **WhatsApp and email**

### Payment & Booking During Physical Allocation

- Unit selection is coordinated by the assigned SM
- Payment is made via **payment link or QR**
- On payment success: booking is confirmed and units are marked as **Booked**

---

## Sales Manager Features

### Customer Listing (Sales Coordination Screen)

- SM sees **only assigned customers** for the selected project
- Displayed information includes:
  - Registration / GHNG summary
  - Journey status
  - VC status
  - Call attended status
  - Feedback status

### VC Calls Management

- Lists callback requests and scheduled calls for the SM's assigned customers
- **Available actions:**
  - **Confirm Slot** — generates a VC link
  - **Reschedule** — sets new date/time, generates a new VC link
  - **Schedule New VC** — select from assigned customers only
- Each VC stores:
  - Schedule history
  - Customer feedback
  - SM feedback
- **Multiple calls per customer** are supported

### Physical Allocation Execution (3-Step Flow)

The physical allocation follows a strict three-step process at the venue:

#### Step 1 — Scan Customer QR at Venue

- **Any SM** can scan **any customer's** QR (not restricted to assigned SM)
- Scanning loads:
  - Customer profile
  - All GHNGs for that customer
  - VC notes and preferences
  - Assigned units list
  - Event context

#### Step 2 — Unit Selection for Multiple GHNGs

- SM selects units for **multiple GHNGs** under the scanned customer
- Unit sources:
  1. **Assigned units list** (recommended) — see [[Allocation-Logic-Algorithm]]
  2. **Common Pool** — used if assigned units are unavailable
- **Selection does NOT lock inventory** — multiple SMs may temporarily select the same unit
- Inventory lock happens **only at Proceed to Pay** (Step 3)

> [!WARNING]
> This is a critical business rule: unit selection is non-exclusive. Two SMs could select the same unit for different customers simultaneously. The conflict is resolved only at Step 3 when the first SM to click "Proceed to Pay" locks the unit.

#### Step 3 — Proceed to Pay (Inventory Lock + Payment)

- SM clicks **Proceed to Pay** after selecting units for all GHNGs
- System calculates a **single combined payable amount** for all selected GHNGs
- Selected units are locked with status **"Paying Now"** — no longer selectable by other SMs
- Payment options: **link or QR**
- **On success** → units transition to **Booked**
- **On failure or cancel** → units are **released back to Available**

See also: [[unit-selection|Unit Selection Grid]] for the customer-facing unit selection interface.

---

## Admin Features

### Physical Allocation Campaign Creation

- Campaign type: **"Physical Event"**
- Admin configures:
  - Project
  - Campaign name
  - Start date/time
  - End date/time
  - Notes

This extends the campaign model documented in [[modules/admin-portal/Allocation|Allocation]] with the "Physical Event" type.

### Upload 1 — Assigned Units

- Admin uploads an **Excel file** containing GHNG and assigned/recommended Unit IDs
- System resolves the Unit IDs and displays full unit details
- This establishes the per-customer recommended unit list used in Step 2 of the allocation flow

### Upload 2 — Common Pool Units

- Admin uploads an **Excel file** listing Unit IDs for the free/common pool
- Validation rules:
  - Units must **exist and be active** in the system
  - **No overlap** with assigned unit lists from Upload 1

### Publish & Send Attendance QR

- Admin clicks **Publish / Send QR** after both uploads are validated
- **Only after publish:**
  - Customers can see and download their Attendance QR
  - QR is sent via WhatsApp and email

### Event Monitoring

- Event status lifecycle: **Created → Published → Active → Completed**
- Basic metrics are optional for the prototype phase

---

## Business Rules Summary

| # | Rule | Scope |
|---|------|-------|
| 1 | One GHNG per registration; ₹999 fee | Customer |
| 2 | One SM per customer per project; all GHNGs mapped to same SM | Customer–SM mapping |
| 3 | One callback request per customer+project (not per GHNG) | Callback |
| 4 | Multiple VC rounds supported; each stores schedule history + both-side feedback | VC |
| 5 | Attendance QR visible to customer only after Admin publishes event | QR / Event |
| 6 | Any SM can scan any customer QR at venue (not restricted to assigned SM) | Physical Allocation |
| 7 | Unit selection does NOT lock inventory — lock happens only at Proceed to Pay | Physical Allocation |
| 8 | Combined payment calculated across all GHNGs for scanned customer | Payment |
| 9 | "Paying Now" lock makes units unselectable by other SMs | Inventory Lock |
| 10 | Payment failure or cancellation releases units back to Available | Inventory Release |
| 11 | Assigned units list is recommended; Common Pool is fallback | Unit Sources |
| 12 | Common Pool units must not overlap with assigned units | Admin Upload Validation |
| 13 | Units in Common Pool must exist and be active | Admin Upload Validation |

---

## Client Inputs Needed

> [!QUESTION] Client Input #1 — Callback Scope
> Confirm that **customer-level callback** is acceptable (one callback request per customer+project, not per GHNG). This means a customer with multiple GHNGs in the same project gets only one callback slot.

> [!QUESTION] Client Input #2 — QR Scope
> Confirm that **customer-level QR** is acceptable (one QR per customer loads all their GHNGs). This means at the physical event, scanning one QR surfaces the full set of GHNGs for that customer.

> [!QUESTION] Client Input #3 — Inventory Lock Timing
> Confirm that **"lock on Proceed to Pay"** (not on unit selection) is acceptable. This means two SMs could temporarily select the same unit for different customers — the first to click Proceed to Pay wins the lock.

> [!QUESTION] Client Input #4 — Common Pool Restrictions
> Confirm that the **Common Pool is unrestricted** (no typology restriction). This means any customer can be allocated any unit from the Common Pool regardless of typology preferences.

> [!QUESTION] Client Input #5 — Unit ID Upload Format
> Confirm that **Admin will provide Unit IDs in Excel files** for both the assigned units list and the common pool. This implies Admin maintains unit-to-GHNG mapping outside the system and uploads it per event.

---

## Related Screens

- [[modules/admin-portal/Allocation|Allocation]] — Campaign creation and management; this module adds the "Physical Event" campaign type
- [[modules/admin-portal/Sales-Managers|Sales Managers]] — SM profile management; SMs referenced throughout this module
- [[modules/admin-portal/Customers|Customers]] — Customer registration data and GHNG records
- [[modules/admin-portal/Inventory-Management|Inventory Management]] — Unit data that feeds into assigned and common pool lists
- [[modules/admin-portal/Tower-View|Tower View]] — Visual inventory view relevant during unit selection
- [[Allocation-Logic-Algorithm]] — Algorithm governing assigned unit recommendations
- [[unit-selection|Unit Selection Grid]] — Customer/SM-facing unit selection interface

## BA Notes

> [!NOTE]
> This module introduces a **dual-mode SM workflow**: (1) remote sales coordination via video calls and callbacks, and (2) on-site physical allocation at venue events. The SM portal must support both modes, with the physical allocation flow being significantly more complex due to real-time inventory contention between multiple SMs at the same venue.

> [!NOTE] Inferred — not confirmed in requirements
> The "Any SM can scan any customer QR" rule at Step 1 suggests that at physical events, SMs operate in a general-purpose capacity rather than strictly serving only their assigned customers. The assigned SM relationship likely matters more during the pre-event VC/callback phase than during the event itself.

> [!NOTE] Inferred — not confirmed in requirements
> The combined payment across multiple GHNGs implies the payment gateway must support a single transaction that maps to multiple unit bookings. The system must handle partial failure scenarios — e.g., if payment succeeds but one unit was locked by another SM between selection and payment confirmation.

> [!QUESTION]
> What is the timeout for the "Paying Now" lock? If a customer abandons the payment flow mid-process, how long before the units are automatically released? This relates to the broader inventory lock timeout question in [[UNANSWERED-QUESTIONS]].

> [!QUESTION]
> How does the system handle the race condition when two SMs click "Proceed to Pay" for the same unit at nearly the same time? Is it first-write-wins at the database level, or is there a queuing mechanism?

> [!QUESTION]
> Are VC recordings stored, or only the feedback and schedule metadata? The source document mentions "VC notes/preferences" loaded at scan time — clarify whether these are SM-entered notes or system-captured data.
