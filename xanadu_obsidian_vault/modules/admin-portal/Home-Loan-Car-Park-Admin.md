---
title: "Home Loan & Car Park — Admin Controls"
type: requirements-extraction
module: admin-portal
source: mind_dump/home_loan_car_park_admin_update.docx
status: extracted
created: 2026-03-12
updated: 2026-03-12
---

# Home Loan & Car Park — Admin Controls

## Purpose

This feature provides Admin with the ability to toggle two post-booking financial add-ons — **Car Park** and **Home Loan Discount** — on a per-registration basis. Toggling either add-on triggers a full recalculation of the Cost Sheet (FAV, line items) and the Payment Schedule (milestone amounts, outstanding balances, carry-forward logic). The controls are accessed from **Admin → Customers → Registration Records** for registrations in a Booked state.

## Source Document

`mind_dump/home_loan_car_park_admin_update.docx`

## Requirements Reference

- Admin toggle for Car Park and Home Loan Discount per booked registration
- Cost Sheet Snapshot showing Agreement Value, EBB, Home Loan Discount, Car Park Amount, FAV, statutory charges
- Payment Schedule Snapshot with milestone-level breakdown
- Recalculation logic on toggle change
- Unit Swap carry-forward rules
- Edge-case handling for negative FAV and overpayments

---

## Functional Description

### Access Path

1. Admin navigates to **Customers → Registration Records** (see [[modules/admin-portal/Customers|Customers]])
2. Admin selects a registration in **Booked** status
3. The registration detail view exposes two toggles:
   - **Car Park** — ON / OFF
   - **Home Loan Discount** — ON / OFF
4. Changing either toggle triggers recalculation of the Cost Sheet and Payment Schedule

### Car Park Toggle

- **ON**: adds a flat Car Park Amount of **₹5,00,000** to the cost sheet
- **OFF**: removes the Car Park Amount from the cost sheet
- The toggle is available only for registrations with Allocation Status = **Booked**
- The Car Park Amount is a fixed value (₹5,00,000) — it is not configurable per unit or typology

### Home Loan Discount Toggle

- **ON**: applies the Home Loan Discount to the cost sheet (discount amount determined by the approved home loan terms for the registration)
- **OFF**: removes the Home Loan Discount from the cost sheet
- The toggle is available only for registrations with Allocation Status = **Booked**

---

## Cost Sheet Snapshot

The Cost Sheet for a registration displays the following line items:

| Line Item | Description |
|-----------|-------------|
| **Agreement Value** | Base price of the unit (determined by typology, floor, unit configuration) |
| **EBB** (Early Bird Benefit) | Discount applied at the time of booking — reduces FAV |
| **Home Loan Discount** | Discount applied when Home Loan is enabled — reduces FAV |
| **Car Park Amount** | Flat ₹5,00,000 when Car Park is ON — increases FAV |
| **FAV** (Final Agreement Value) | Computed value: `Agreement Value + Car Park Amount − EBB − Home Loan Discount` |
| **Stamp Duty** | Statutory charge calculated on the FAV (percentage as per state regulations) |
| **Registration Charges** | Government registration charges |
| **GST** | Goods and Services Tax applicable on the transaction |

### FAV Calculation Formula

```
FAV = Agreement Value
    + Car Park Amount (₹5,00,000 if ON, ₹0 if OFF)
    − EBB
    − Home Loan Discount (if ON)
```

### Business Rules — Cost Sheet

- **BR-CSLH-01**: FAV must never be negative. If the sum of EBB + Home Loan Discount exceeds Agreement Value + Car Park Amount, the system must prevent the toggle or flag an error.
- **BR-CSLH-02**: EBB is locked at the time of booking and does not change when Car Park or Home Loan Discount is toggled.
- **BR-CSLH-03**: Stamp Duty, Registration Charges, and GST are recalculated whenever FAV changes.
- **BR-CSLH-04**: Car Park Amount is a flat ₹5,00,000 regardless of unit typology, tower, or floor.

---

## Payment Schedule Snapshot

The Payment Schedule displays milestone-level payment details for the registration:

| Column | Description |
|--------|-------------|
| **GHNG Ref** | The GHNG identifier linking the milestone to the registration |
| **Milestone Name** | Name of the construction/payment milestone (e.g., "On Booking", "On Agreement", "Slab 1", etc.) |
| **% Due** | Percentage of FAV due at this milestone |
| **Principal Amount** | Computed: `FAV × (% Due / 100)` |
| **GST** | GST component for this milestone |
| **Due Date** | Date by which the milestone payment is expected |
| **Paid Amount** | Amount already received against this milestone |
| **Outstanding** | Remaining amount: `Principal + GST − Paid` |

### Business Rules — Payment Schedule

- **BR-PSLH-01**: When a toggle changes, the system recalculates the Principal Amount for every milestone using the updated FAV and the existing milestone percentages.
- **BR-PSLH-02**: Paid amounts are **never** altered by a recalculation. They represent actual money received and are immutable.
- **BR-PSLH-03**: Outstanding is recomputed as `(new Principal + GST) − Paid Amount` for each milestone.
- **BR-PSLH-04**: If a milestone has been overpaid (i.e., Paid > new Principal + GST), the excess is treated as a **credit carry-forward** and applied to the next outstanding milestone.
- **BR-PSLH-05**: Milestone percentages (% Due) are not altered by the toggle — only the absolute Principal amounts change because FAV changed.
- **BR-PSLH-06**: Due Dates are not altered by the toggle — they remain as originally scheduled.

---

## Recalculation Logic on Toggle Change

When Admin toggles Car Park or Home Loan Discount:

1. **Recalculate FAV** using the updated formula
2. **Recalculate Principal** for every milestone: `new FAV × (milestone % / 100)`
3. **Recalculate GST** for every milestone based on the new Principal
4. **Preserve Paid amounts** — no change to any paid figures
5. **Recompute Outstanding** for every milestone: `new Principal + new GST − Paid`
6. **Handle overpayments**: if any milestone's Paid exceeds new (Principal + GST), compute the excess as credit
7. **Apply credit carry-forward**: excess from overpaid milestones rolls forward to the next milestone(s) with outstanding balance
8. **Update the Cost Sheet** with the new FAV, Car Park Amount, and Home Loan Discount values
9. **Log the change** in the audit trail (see Audit section below)

### Recalculation Example

> Suppose original FAV = ₹1,00,00,000. Admin enables Car Park (₹5,00,000). New FAV = ₹1,05,00,000.
> Milestone "Slab 1" was 10% = ₹10,00,000 (old). New Principal = ₹10,50,000.
> If ₹10,00,000 was already paid, Outstanding = ₹50,000 (plus GST delta).
> If ₹11,00,000 was already paid against old principal, excess ₹50,000 carries forward.

---

## Unit Swap

When a booked customer undergoes a **Unit Swap** (reassigned from one unit to another), the following carry-forward rules apply:

### Carry-Forward Items

| Item | Behaviour on Unit Swap |
|------|------------------------|
| **Car Park** | Setting (ON/OFF) carries forward to the new unit |
| **EBB** | Amount carries forward to the new unit |
| **Home Loan Discount** | Setting and discount amount carry forward to the new unit |
| **Agreement Value** | Recalculated based on the **new unit** (typology, floor, configuration) |
| **FAV** | Recalculated: `New Agreement Value + Car Park − EBB − Home Loan Discount` |

### Payment Redistribution on Unit Swap

- **BR-SWAP-01**: All existing payments (Paid amounts) are preserved and redistributed across the new unit's milestone schedule.
- **BR-SWAP-02**: The new unit may have different milestone percentages — Principal amounts are recalculated against the new FAV and new percentages.
- **BR-SWAP-03**: If total payments already made exceed the new FAV, the excess is exposed to the finance team for refund processing.
- **BR-SWAP-04**: The milestone schedule structure (names, percentages, dates) may differ for the new unit — the system maps payments to the new milestones in sequence.

---

## Edge Cases

| Edge Case | Expected Behaviour |
|-----------|--------------------|
| **FAV would go negative** | System must prevent the toggle or raise a validation error. FAV must never be negative (BR-CSLH-01). |
| **Customer has overpaid a milestone** | Excess amount is computed and carried forward to subsequent milestones. |
| **Customer has overpaid the entire FAV** | Total overpayment is flagged and exposed to the finance team for manual refund processing. |
| **Toggle change on a fully-paid registration** | Recalculation still occurs. If new FAV < total paid, overpayment exposed to finance. If new FAV > total paid, new outstanding appears on remaining milestones. |
| **Unit Swap to a cheaper unit** | New Agreement Value is lower. EBB/Car Park/Home Loan carry forward. Likely overpayment → expose to finance for refund. |
| **Unit Swap to a more expensive unit** | New Agreement Value is higher. New outstanding balance is distributed across remaining milestones. |

---

## Audit Logging

- **Every toggle change** (Car Park ON→OFF, OFF→ON, Home Loan Discount ON→OFF, OFF→ON) must be logged with:
  - Timestamp
  - Admin user who performed the change
  - Registration / GHNG reference
  - Previous state and new state of the toggle
  - Previous FAV and new FAV
- **Every Unit Swap** must be logged with:
  - Old unit and new unit details
  - Old FAV and new FAV
  - Payment redistribution summary
  - Admin user who performed the swap
- All audit records are immutable — they cannot be edited or deleted

---

## Requirements Traceability

| Requirement | Source | Status |
|-------------|--------|--------|
| Admin toggle for Car Park per registration | home_loan_car_park_admin_update.docx | Extracted |
| Admin toggle for Home Loan Discount per registration | home_loan_car_park_admin_update.docx | Extracted |
| Car Park flat amount ₹5,00,000 | home_loan_car_park_admin_update.docx | Extracted |
| FAV calculation formula | home_loan_car_park_admin_update.docx | Extracted |
| Cost Sheet line items (Agreement Value, EBB, HLD, Car Park, FAV, Stamp Duty, Reg Charges, GST) | home_loan_car_park_admin_update.docx | Extracted |
| Payment Schedule with milestone rows | home_loan_car_park_admin_update.docx | Extracted |
| Recalculation of FAV and milestones on toggle | home_loan_car_park_admin_update.docx | Extracted |
| Paid amounts preserved on recalculation | home_loan_car_park_admin_update.docx | Extracted |
| Credit carry-forward for overpayments | home_loan_car_park_admin_update.docx | Extracted |
| Unit Swap carry-forward rules | home_loan_car_park_admin_update.docx | Extracted |
| FAV never negative (edge case) | home_loan_car_park_admin_update.docx | Extracted |
| Overpayment exposed to finance for refund | home_loan_car_park_admin_update.docx | Extracted |
| Audit logging for all changes | home_loan_car_park_admin_update.docx | Extracted |

---

## Related Screens

- [[modules/admin-portal/Customers|Customers]] — entry point; Car Park and Home Loan toggles accessed from registration detail
- [[modules/admin-portal/Inventory-Management|Inventory Management]] — unit details, typology, and agreement values
- [[modules/admin-portal/Tower-View|Tower View]] — visual inventory; unit swap target selection
- [[modules/payments/Milestone-Payments|Milestone Payments]] — payment schedule management and payment tracking
- [[modules/admin-portal/Offline-Milestone-Payment|Offline Milestone Payment]] — offline payment entries that affect milestone Paid amounts

## BA Notes

> [!NOTE] Inferred — not confirmed in requirements
> The document does not specify whether Car Park Amount (₹5,00,000) is globally configured or hardcoded. It is described as a flat amount, but it is unclear whether this value can be changed at the project level or per typology in a future release.

> [!NOTE] Inferred — not confirmed in requirements
> The carry-forward logic for overpayments implies a sequential milestone model where excess from milestone N flows to milestone N+1. If the milestone structure is non-sequential (e.g., parallel milestones), the carry-forward order needs clarification.

> [!QUESTION]
> How is the Home Loan Discount amount determined? Is it a fixed percentage of Agreement Value, a flat amount per approved loan, or derived from the loan terms? The source document references it as a toggle but does not specify the discount calculation method.

> [!QUESTION]
> On Unit Swap, what happens to the GST already paid on old milestones? Is GST recalculated on the new FAV, and if so, how are GST credits/debits handled with the tax authority?

> [!QUESTION]
> Can Car Park and Home Loan Discount be toggled independently, or are there dependencies (e.g., Home Loan Discount only available if a home loan application is approved)?
