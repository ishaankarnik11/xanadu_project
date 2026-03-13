---
title: "Allocation Logic — Naigaon Algorithm"
type: requirements-extraction
module: allocation-engine
source: "mind_dump/Allocation Logic - Naigaon - 16th Sep.pdf"
status: extracted
created: 2026-03-12
updated: 2026-03-12
---

# Allocation Logic — Naigaon Algorithm

This document captures the full allocation algorithm designed for the **Naigaon project**, extracted from a 13-page internal mind-dump dated 16th September. It defines how units are pre-allocated to registered customers, how customers are dropped through towers and bands when they lose priority, and how the two-day allocation event is structured.

> [!NOTE]
> This algorithm was documented for a specific allocation event (28 Sep / 2 Oct). The parameters (tower count, unit counts, registration numbers) are point-in-time snapshots. The **logic and rules** are the reusable requirements; the **numbers** are Naigaon-specific context.

**Related screens and documents:**
- [[modules/allocation-engine/unit-selection|Unit Selection Grid]] — customer-facing inventory picker during allocation
- [[modules/admin-portal/Allocation|Allocation Campaigns]] — admin-side campaign creation and management
- [[modules/customer-portal/allotment|Allotment]] — customer-facing allocation confirmation interface

---

## Tower Sequence

Towers are released in a strict preference order. The algorithm allocates customers into **1st Preference** towers first. 2nd and 3rd Preference towers are opened only if demand exceeds 1st Preference capacity, controlled by an admin backend enabler.

### 1st Preference — RERA Approved

| Sequence | Tower Number | Tower Name |
|----------|-------------|------------|
| 1 | Tower 8 | Crest |
| 2 | Tower 9 | Triumph |
| 3 | Tower 10 | Crown |
| 4 | Tower 13 | Prestige |
| 5 | Tower 14 | Horizon |
| 6 | Tower 15 | Radiance |
| 7 | Tower 6 | Aspire |
| 8 | Tower 7 | Blossom |
| 9 | Tower 12 | Pinnacle |

### 2nd Preference — Not RERA Approved

| Sequence | Tower Number | Tower Name |
|----------|-------------|------------|
| 10 | Tower 16 | Fortune |
| 11 | Tower 17 | Bright |
| 12 | Tower 18 | Grand |

### 3rd Preference — Not RERA Approved

| Sequence | Tower Number | Tower Name |
|----------|-------------|------------|
| 13 | Tower 1 | Dawn |
| 14 | Tower 2 | Aura |
| 15 | Tower 3 | Glory |
| 16 | Tower 4 | Pride |
| 17 | Tower 5 | Grace |
| 18 | Tower 11 | Prime |

> [!WARNING]
> 2nd and 3rd Preference towers are **not RERA approved**. They are only opened via admin backend action based on Day 1 allocation response. Default allocation is restricted to 1st Preference towers.

---

## Macro Numbers (as of 12 Sep)

These figures provide context for the algorithm's design rationale:

| Parameter | Value |
|-----------|-------|
| Towers (1st Preference) | 9 |
| Units per tower | 247 |
| Total units (1st Preference) | 2,223 |
| Total registrations | 5,813 |
| Total units mapped (across all preferences) | 6,220 |
| Registration-to-unit ratio | ~2.8:1 |
| Estimated customers waiting per pre-allocated unit | 3 |

---

## Band Segmentation (Step 1)

Each tower has **35 floors** divided into **4 bands** of 7 floors each (except the combined Band 2+1 which covers 14 floors):

| Band | Floor Range | Floor Count |
|------|------------|-------------|
| Band 5 (highest) | Floor 29–35 | 7 |
| Band 4 | Floor 22–28 | 7 |
| Band 3 | Floor 15–21 | 7 |
| Band 2+1 (lowest) | Floor 01–14 | 14 |

### Unit Columns per Floor

Each floor has **8 unit positions** with the following areas:

| Column | Unit Name | Area (sq ft) | Typology |
|--------|-----------|--------------|----------|
| 1 | Unit-1 | 322 | 1 BHK |
| 2 | Unit-2 | 322 | 1 BHK |
| 3 | Unit-3 | 621 | 2 BHK |
| 4 | Unit-4 | 484 | 2 BHK |
| 5 | Unit-5 | 322 | 1 BHK |
| 6 | Unit-6 | 322 | 1 BHK |
| 7 | Unit-7 | 484 | 2 BHK |
| 8 | Unit-8 | 621 | 2 BHK |

> [!NOTE] Inferred — not confirmed in requirements
> The typology labels (1 BHK / 2 BHK) are inferred from area sizes matching the "1 BHK Growth" (~323 sq ft), "2 BHK Growth" (~485 sq ft), and "2 BHK Rise" (~621 sq ft) labels observed in the [[modules/allocation-engine/unit-selection|Unit Selection Grid]]. Minor area differences (e.g., 322 vs 323, 484 vs 485) may be rounding between documents.

---

## Pre-Allocation (Step 2)

Before the allocation event begins:

- Each unit is **pre-allocated with 3 registered customers** (matching the ~2.8:1 registration ratio).
- Customers are assigned a **GHNG number** (e.g., `GHNG-1000008368-F`) which is their registration identifier.
- On Day 1, **5,000 GHNG numbers** are mapped to the pre-allocation grid.

Pre-allocation defines the starting position. Actual unit ownership is determined by who completes payment first during the live allocation window.

---

## Customer Drop Logic (Step 3)

When a customer loses their pre-allocated unit, the algorithm moves them to the next available unit using a deterministic drop sequence.

### Case 1 — Another Customer Pays First

When one of the 3 pre-allocated customers completes payment, the remaining customers are dropped:

1. **Drop one band down** (e.g., Band 5 → Band 4)
2. Within the new band, scan **top to bottom** (highest floor first)
3. On each floor, scan **left to right** (Unit-1 through Unit-8)
4. Assign the **next available unit** found

### Case 2 — Customer Does Not Login on Time

- The system **holds the pre-allocated unit for 30 minutes maximum**, or until another customer is allocated to that unit — whichever comes first.
- While waiting, the algorithm proactively checks for the **next available unit** and places a **hold** on it.
- If the held fallback unit also gets allocated (to another customer who arrived first), the algorithm drops the customer again following the same band-down, top-to-bottom, left-to-right logic.

### Case 3 — No More Bands Available in Current Tower

When a customer has been dropped through all bands in their current tower with no available units:

1. The algorithm moves the customer to the **next tower in the sequence** (see Tower Sequence above).
2. Allocation restarts from **Band 5** (highest band) of the new tower.
3. The same drop logic (top-to-bottom, left-to-right) applies within the new tower.

---

## Macro Rules Summary

These rules govern the overall allocation behaviour:

1. **Band segmentation**: 35 floors divided into 4 bands. Each unit is pre-allocated to 3 customers.
2. **Allocation trigger**: Allocation starts per the pre-allocated mapping when the campaign opens.
3. **Drop triggers**:
   - **(a)** Another customer completes booking → remaining pre-allocated customers drop per the band-down logic.
   - **(b)** No booking within **15 minutes** → a **dummy customer** takes over the unit and pushes non-booked customers into the drop sequence.
4. **Drop order**: Next band down → top-to-bottom floor scan → left-to-right unit scan.
5. **Queue cap**: Maximum **10 customers** may be queued against any single unit at any time. The 11th customer is immediately assigned the next available unit.
6. **Inactivity block**: A **dummy user** blocks a unit after **15 minutes** of inactivity, forcing all queued customers to drop.

> [!WARNING]
> Two different hold/timeout values appear in the source document: **30 minutes** (Case 2 — login hold) and **15 minutes** (Macro Rule 3b / Rule 6 — dummy customer takeover). Clarify whether these are two separate timers or whether one supersedes the other. See [[UNANSWERED-QUESTIONS]].

---

## Two-Day Allocation Process

The Naigaon allocation is split across two days with fundamentally different mechanics:

### Day 1 — Pre-Allocated (28th Sep)

| Parameter | Value |
|-----------|-------|
| Mode | Pre-allocated |
| Customers per unit | 3 |
| GHNG numbers mapped | 5,000 |
| Towers available | 1st Preference (9 towers, admin default) |
| Drop logic | Active — band-down, top-to-bottom, left-to-right |
| Queue cap | 10 customers per unit |

- Customers receive their pre-allocated unit assignment before the event.
- The allocation engine manages drops, holds, and reassignments in real time.
- Admin may enable 2nd/3rd Preference towers during Day 1 based on demand.

### Day 2 — Open Booking (2nd Oct)

| Parameter | Value |
|-----------|-------|
| Mode | Open / first-come-first-served |
| Pre-allocation | None |
| Style | "BookMyShow-style" fastest-finger-first |
| Towers available | Based on Day 1 remaining inventory + admin enablement |

- No pre-allocation mapping. All remaining registered customers compete for remaining inventory.
- First customer to complete payment secures the unit.

---

## Admin Access & Controls

Admin capabilities during the allocation event:

| Capability | Description |
|------------|-------------|
| Tower preference gating | Default: 1st Preference towers only. Admin enables 2nd/3rd Preference towers via backend. |
| Manual GHNG assignment | Admin can move a specific GHNG number to a specific unit. However, if other customers are already in the queue, **fastest-finger-first supersedes** the manual assignment. |
| Dashboard visibility | Admin sees allocated count + waitlist per unit and per tower in real time. |

> [!QUESTION]
> How does the "fastest-finger-first supersedes" rule interact with admin manual assignment? If admin assigns GHNG-X to Unit-Y but GHNG-Z is already paying for Unit-Y, does GHNG-X get dropped, or does the admin assignment override?

---

## Refund & Cancellation Process

Post-allocation cancellations follow a **4-stage linear approval pipeline**:

### Stage Flow

| Stage | Actor | Action |
|-------|-------|--------|
| 1. Initiation | Customer | Initiates cancellation → enters reason → double confirmation → moves to **cancellation bucket** |
| 2. M&SS Review | M&SS Team | Reviews cancellation with **Easebuzz Transaction ID** → Approve or Reject |
| 3. Finance Review | Finance Team | Reviews → Approve or Reject |
| 4. Pre-Audit Review | Pre-Audit Team | Reviews → Approve or Reject |
| 5. Banking Execution | Banking Team | Executes refund → enters **refund reference ID** |

### Tracking Dashboard

- Linear dashboard showing all stages per cancellation request.
- Each stage displays a **green check** (approved/complete) or **red cross** (rejected/pending).
- Primary audience: M&SS team for tracking pipeline status.

> [!NOTE] Inferred — not confirmed in requirements
> The Easebuzz Transaction ID reference confirms Easebuzz as the payment gateway. This aligns with transaction data observed in the [[modules/customer-portal/allotment|Allotment]] and payment screens.

---

## Key Domain Terms

| Term | Definition |
|------|-----------|
| **GHNG** | Customer registration number (e.g., `GHNG-1000008368-F`). Used as the unique identifier throughout allocation. |
| **Band** | A vertical segment of floors within a tower (7 floors per band, except Band 2+1 which has 14). Customers drop between bands during reallocation. |
| **Tower Sequence** | The priority order in which towers are used for allocation, determined by RERA approval status. |
| **Drop** | The process of moving a customer from their current unit assignment to the next available unit when they lose priority. |
| **Dummy Customer** | A system-generated placeholder that blocks a unit after 15 minutes of inactivity, forcing real customers in the queue to drop. |
| **Pre-Allocation** | The assignment of 3 registered customers to each unit before the allocation event begins (Day 1 only). |
| **1st / 2nd / 3rd Preference** | Tower groupings by RERA approval status and allocation priority. |
| **M&SS** | Team responsible for first-level review of cancellation/refund requests. |
| **Easebuzz** | Payment gateway used for transaction processing. Transaction IDs from Easebuzz are used in the refund pipeline. |

---

## Open Questions from This Document

These items have been added to [[UNANSWERED-QUESTIONS]]:

1. **30-min hold vs 15-min dummy takeover**: Are these two separate timers? Does the 15-min dummy activation happen inside the 30-min hold window, or are they different scenarios?
2. **Queue cap enforcement**: When the 11th customer arrives and is moved to the next available unit, do they go to the same band or restart from Band 5?
3. **Day 2 algorithm**: Does Day 2 use any drop logic at all, or is it purely first-come-first-served with no queue/band mechanics?
4. **Band 2+1 combined range**: Why are Bands 1 and 2 combined into a single 14-floor band? Is this an intentional design choice (lower floors are less desirable) or a simplification?
5. **Admin manual assignment vs fastest-finger-first**: Exact interaction rules when both are in play simultaneously.
6. **Cross-typology drops**: When a customer drops from a 2 BHK unit (Unit-3, 621 sq ft), can they land on a 1 BHK unit (Unit-1, 322 sq ft)? Or does the algorithm respect typology boundaries?

---

## Requirements Traceability

| Requirement / Rule | Source Location (in PDF) | Captured In |
|--------------------|--------------------------|-------------|
| Tower sequence (18 towers, 3 preference tiers) | Page 1–2 | [[#Tower Sequence]] |
| Band segmentation (4 bands, 35 floors) | Page 3 | [[#Band Segmentation (Step 1)]] |
| Pre-allocation (3 customers per unit) | Page 4 | [[#Pre-Allocation (Step 2)]] |
| Drop logic (band-down, top-to-bottom, left-to-right) | Pages 5–7 | [[#Customer Drop Logic (Step 3)]] |
| 30-minute hold timer | Page 6 | [[#Case 2 — Customer Does Not Login on Time]] |
| 15-minute dummy customer activation | Page 8 | [[#Macro Rules Summary]] Rule 6 |
| 10-customer queue cap | Page 8 | [[#Macro Rules Summary]] Rule 5 |
| Day 1 pre-allocated / Day 2 open booking | Page 9–10 | [[#Two-Day Allocation Process]] |
| Admin tower enablement | Page 10 | [[#Admin Access & Controls]] |
| 4-stage refund/cancellation pipeline | Pages 11–13 | [[#Refund & Cancellation Process]] |
