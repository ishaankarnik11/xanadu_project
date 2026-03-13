---
title: "Allocation Campaigns — Admin Panel Detailed Spec"
type: requirements-extraction
module: admin-portal
source: "mind_dump/Admin_Allocation_screen.docx"
status: extracted
created: 2026-03-12
updated: 2026-03-12
---

# Allocation Campaigns — Admin Panel Detailed Spec

> Extracted from `mind_dump/Admin_Allocation_screen.docx` (v0.1, Scope: Admin Panel).
> See also: [[Allocation|Allocation Campaigns]] for the screen-level overview, [[Allocation-Logic-Algorithm]] for the engine's internal logic.

---

## 1. Overview

The Allocation Control module gives Admin full control over unit allocation through **Allocation Campaigns**. Three operational modes exist:

| Mode | Behaviour |
|------|-----------|
| **Dynamic Campaign** | Round-based allocation engine with configurable round duration and a max-queue-per-unit cap |
| **Static Campaign** | Simple, non-round-based allocation with campaign-level reporting only |
| **Registration-Only** (default) | No allocations occur; only registrations and post-booking flows are available |

Registration-Only is the **baseline state** — the system falls back to it whenever no campaign is active.

---

## 2. Roles & Access

| Role | Access |
|------|--------|
| **Admin** | Full access to the Allocation screen and all related APIs |
| **Non-admin / Customer** | No access to the Allocation screen or APIs |

---

## 3. Key Concepts

### 3.1 Campaign

A **Campaign** is a configuration record that defines allocation behaviour for a specific time window. It is the central entity of Allocation Control.

### 3.2 Campaign Types

| Type | Description |
|------|-------------|
| **Dynamic** | Round-based allocation with queue caps per unit. The campaign window is automatically split into rounds. |
| **Static** | Simple allocation without rounds or queue mechanics. Reporting is at the campaign level only. |

### 3.3 Registration-Only Mode

The default mode when no campaign is active. Customers can register and complete post-booking flows, but no unit allocation takes place.

### 3.4 Campaign Status (Time-Based, Automatic)

| Status | Condition |
|--------|-----------|
| **Upcoming** | `now < Start Time` |
| **Active** | `Start Time ≤ now ≤ End Time` |
| **Expired** | `now > End Time` |

> [!NOTE] Inferred — not confirmed in requirements
> Status transitions are purely time-driven; there is no manual "Activate" action. The only manual override is **Stop Allocation Now**, which forces expiry (see Section 6).

---

## 4. Campaign Lifecycle & Immutability Rules

These are hard business rules — no exceptions:

1. **Immutable after creation** — once a campaign is saved, all fields become read-only. There is no Edit action.
2. **No overlapping windows** — the system must reject any new campaign whose `[Start Time, End Time]` range overlaps with an existing campaign. A validation error is raised on save.
3. **Change by replacement** — to alter campaign parameters, Admin must create a new campaign with a non-overlapping window.
4. **Registration-Only is the fallback** — whenever no campaign is Active, the system operates in Registration-Only mode.

> [!WARNING]
> The immutability constraint means that any misconfiguration (wrong dates, wrong type) requires creating a replacement campaign. If the wrong campaign is already Active, Admin must use **Stop Allocation Now** first.

---

## 5. Campaign Creation — Field Specification

### 5.1 Common Fields (All Campaign Types)

| Field | Type | Mandatory | Validation / Notes |
|-------|------|-----------|--------------------|
| Campaign Name | Text | Yes | Free-text identifier for the campaign |
| Allocation Type | Dropdown | Yes | Options: `Dynamic`, `Static` |
| Start Time | Datetime (IST) | Yes | Must be a future datetime; must not overlap with any existing campaign window |
| End Time | Datetime (IST) | Yes | Must be after Start Time; must not overlap with any existing campaign window |
| Description | Text | No | Optional campaign notes |
| Created By | Auto-populated | — | System records the Admin user who created the campaign |
| Created At | Auto-populated | — | System records the creation timestamp |

### 5.2 Dynamic-Only Fields

These fields appear **only** when Allocation Type = `Dynamic`:

| Field | Type | Mandatory | Validation / Notes |
|-------|------|-----------|--------------------|
| Round Time (minutes) | Integer | Yes | Defines round duration in minutes. The campaign window `[Start Time, End Time]` is automatically divided into rounds of this length. |
| Max Queue per Unit | Integer | Yes | Maximum number of customers allowed in the queue for a single unit at any time during a round. |
| Unit Inventory / Mapping Upload | CSV file | Yes | Pre-mapped registrations-to-units file. Must be uploaded at campaign creation time. |

### 5.3 Static-Only Fields

Static campaigns use **only** the common fields listed in 5.1. No additional parameters are required — no rounds, no queue caps, no CSV upload.

---

## 6. Screen 1 — Campaign Management (List + Form + Banner)

This is the primary Allocation Control screen.

### 6.1 Current Mode Banner

Displayed at the top of the screen. Shows the system's current allocation state:

| Current State | Banner Content |
|---------------|----------------|
| Dynamic campaign active | Campaign name, type "Dynamic", active time window |
| Static campaign active | Campaign name, type "Static", active time window |
| No active campaign | "Registration-Only" indicator |

### 6.2 New Campaign Form

A creation form with all fields from Section 5, contextually showing Dynamic-only fields when the type is set to Dynamic.

| Action | Behaviour |
|--------|-----------|
| **Save** | Validates all mandatory fields and overlap rules, then creates the campaign (immutable from this point) |
| **Reset** | Clears all form fields to defaults |

### 6.3 Campaign Listing Table

| Column | Description |
|--------|-------------|
| Campaign Name | Name of the campaign |
| Allocation Type | Dynamic or Static |
| Start Time | Campaign start datetime (IST) |
| End Time | Campaign end datetime (IST) |
| Status | Upcoming, Active, or Expired (time-derived) |
| Actions | Context-sensitive action buttons (see below) |

### 6.4 Campaign Actions

| Action | Availability | Behaviour |
|--------|-------------|-----------|
| **View** | All campaigns | Opens the campaign detail screen (Screen 2 for Dynamic, Screen 3 for Static) |
| **Download Booked** | All campaigns | Downloads the Booked Registrations CSV for the campaign |
| **Download Pending** | All campaigns | Downloads the Pending Registrations CSV for the campaign |
| **Stop Allocation Now** | Active campaigns only | Sets `End Time = now`, status immediately becomes **Expired**, system falls back to Registration-Only |

> [!WARNING]
> **Stop Allocation Now** is irreversible. Because campaigns are immutable, the original End Time cannot be restored. A new campaign must be created to resume allocation.

---

## 7. Screen 2 — Dynamic Campaign Detail (Round-Wise View)

Accessed via the **View** action on a Dynamic campaign.

### 7.1 Header & KPIs

| KPI | Description |
|-----|-------------|
| Total Units | Count of units included in the campaign (from the uploaded CSV mapping) |
| Total Bookings | Total confirmed bookings across all rounds |
| Dummy Bookings | Total dummy/test bookings across all rounds |

### 7.2 Round Table

Rounds are **auto-generated** by dividing the campaign window `[Start Time, End Time]` into segments of `Round Time` minutes.

| Column | Description |
|--------|-------------|
| Round # | Sequential round number (1, 2, 3 …) |
| Start Time | Computed start of the round |
| End Time | Computed end of the round |
| Total Bookings | Confirmed bookings made during this round |
| Dummy Bookings | Dummy/test bookings during this round |
| Download | Downloads the round-level Booked Registrations CSV |

> [!NOTE] Inferred — not confirmed in requirements
> If `(End Time - Start Time)` is not evenly divisible by `Round Time`, the final round is likely truncated (shorter than the configured duration). The source document does not specify this edge case.

---

## 8. Screen 3 — Static Campaign Detail

Accessed via the **View** action on a Static campaign.

### 8.1 Layout

| Element | Description |
|---------|-------------|
| Campaign Header | Campaign name, type, time window, status |
| Total Units Sold | Aggregate count of units sold during the campaign |
| Download Bookings CSV | Exports a CSV of all bookings for the campaign |

Static campaigns have no round breakdown — all reporting is campaign-level.

---

## 9. Data Exports

### 9.1 Campaign-Level Booked Registrations CSV

Available for both Dynamic and Static campaigns.

| Column | Description |
|--------|-------------|
| GHNG | GHNG identifier |
| Campaign | Campaign name |
| Type | Dynamic or Static |
| Round # | Round number (Dynamic only; blank for Static) |
| Customer | Customer name / identifier |
| Unit | Allocated unit |
| Booking Date | Date of booking |
| Transaction | Transaction reference |

### 9.2 Campaign-Level Pending Registrations CSV

Available for both Dynamic and Static campaigns. Contains registrations that have not yet resulted in a booking.

### 9.3 Round-Level Booked Registrations CSV (Dynamic Only)

Same schema as the campaign-level Booked Registrations CSV, filtered to a specific round. Downloaded from the round row in Screen 2.

---

## 10. Business Rules Summary

| # | Rule | Source |
|---|------|--------|
| BR-AC-01 | Campaigns are **immutable** after creation — no edit action exists | Section 4 |
| BR-AC-02 | No two campaigns may have overlapping time windows | Section 4 |
| BR-AC-03 | Campaign status is **time-derived**: Upcoming, Active, Expired | Section 3.4 |
| BR-AC-04 | Registration-Only is the default mode when no campaign is active | Section 1 |
| BR-AC-05 | **Stop Allocation Now** sets `End Time = now`, immediately expiring the campaign | Section 6.4 |
| BR-AC-06 | Dynamic campaigns auto-generate rounds from `Round Time` minutes | Section 7.2 |
| BR-AC-07 | Dynamic campaigns enforce `Max Queue per Unit` — max customers in queue per unit | Section 5.2 |
| BR-AC-08 | Dynamic campaigns require a pre-mapped Unit Inventory CSV at creation | Section 5.2 |
| BR-AC-09 | Only Admin role has access to the Allocation screen and APIs | Section 2 |
| BR-AC-10 | All campaign datetimes are in IST (Indian Standard Time) | Section 5.1 |

---

## 11. Requirements Traceability

| Requirement | Source | Covered |
|-------------|--------|---------|
| Dynamic allocation with rounds and queue caps | Admin_Allocation_screen.docx | Yes — Dynamic campaign type |
| Static allocation with campaign-level reporting | Admin_Allocation_screen.docx | Yes — Static campaign type |
| Registration-Only default mode | Admin_Allocation_screen.docx | Yes — fallback when no campaign active |
| Campaign immutability | Admin_Allocation_screen.docx | Yes — no edit action, replace-only model |
| No overlapping campaigns | Admin_Allocation_screen.docx | Yes — validation rule at creation |
| Stop Allocation Now | Admin_Allocation_screen.docx | Yes — force-expire active campaign |
| Round-wise reporting for Dynamic | Admin_Allocation_screen.docx | Yes — Screen 2 round table |
| CSV exports (booked, pending, round-level) | Admin_Allocation_screen.docx | Yes — Section 9 |

---

## Related

- [[Allocation|Allocation Campaigns]] — screen-level overview and screenshots
- [[Allocation-Logic-Algorithm]] — internal allocation engine logic and algorithm details
- [[modules/admin-portal/Customers|Customers]] — "Allocation Opened" banner reflects active campaigns
- [[modules/admin-portal/Config|Config]] — tower activation controls inventory availability
- [[modules/admin-portal/Tower-View|Tower View]] — visual inventory during allocation
- [[UNANSWERED-QUESTIONS]] — open questions about allocation behaviour

---

## Open Questions from This Extraction

> [!QUESTION]
> What happens to the final round in a Dynamic campaign if `(End Time - Start Time)` is not evenly divisible by `Round Time`? Is the last round truncated, extended, or rejected at creation?

> [!QUESTION]
> Does the "Max Queue per Unit" cap apply across all rounds or is it reset per round? (i.e., can a customer who was in the queue in Round 1 join again in Round 2?)

> [!QUESTION]
> What is the format and required schema of the Unit Inventory / Mapping Upload CSV for Dynamic campaigns? What validation is performed on upload?

> [!QUESTION]
> When **Stop Allocation Now** is triggered during an active Dynamic campaign mid-round, what happens to customers currently in a unit queue? Are they immediately ejected, or do they get a grace period?

> [!QUESTION]
> Are Booked and Pending CSV downloads available for Upcoming campaigns (before any activity has occurred), or only for Active and Expired campaigns?

> [!QUESTION]
> What distinguishes a "Dummy Booking" from a regular booking in the Dynamic campaign KPIs and round table? Is this an admin-initiated test booking?
