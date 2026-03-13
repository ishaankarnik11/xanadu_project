---
title: "Offline Unit Assignment — Admin Feature"
type: requirements-extraction
module: admin-portal
source: mind_dump/HOABL_Offline_Unit_Assignment.docx
status: extracted
created: 2026-03-12
updated: 2026-03-12
---

# Offline Unit Assignment — Admin Feature

## Purpose

This feature adds an **Assign Unit** action to the Admin Portal, enabling administrators to manually assign a unit to a registered customer and record the booking payment details — all without requiring the customer to go through the online allocation and payment flow. It is accessed from **Admin → Customers → Registration Records** and is intended for scenarios where the booking transaction occurred offline (e.g., in-person payment at the sales office, bank transfer processed outside the portal).

## Source Document

`mind_dump/HOABL_Offline_Unit_Assignment.docx`

## Requirements Reference

- New "Assign Unit" action in the Customers registration listing
- Eligibility criteria for offline unit assignment
- Form fields with validation rules
- System actions on successful assignment (Mavis, LSQ, GHNG, notifications)
- Audit logging

---

## Access Path

1. Admin navigates to **Customers → Registration Records** (see [[modules/admin-portal/Customers|Customers]])
2. Admin locates the target registration row
3. Admin clicks **More** → **Assign Unit** (visible only for eligible registrations)
4. The Assign Unit form opens as a modal or detail panel

---

## Eligibility Criteria

A registration is eligible for offline unit assignment only when **all** of the following conditions are met:

| Condition | Rule |
|-----------|------|
| **Allocation Status** | Must be **Registered** (i.e., the customer has completed ₹999 registration but has not yet been allocated or booked a unit) |
| **No Unit Allotted** | The registration must not already have a unit assigned — the Allotted Unit field must be empty |
| **Target Unit Status** | Only units with status **Available** or **Reserved** can be assigned. Units that are Sold, Disabled, or Blocked are not eligible. |

### Business Rules — Eligibility

- **BR-OUA-01**: The "Assign Unit" action is hidden or disabled for registrations that do not meet all eligibility criteria.
- **BR-OUA-02**: A single GHNG can only be associated with one booking. If a GHNG already has an active booking, the system must prevent a second unit assignment.
- **BR-OUA-03**: Only **Available** or **Reserved** units can be selected in the unit dropdown. The system must filter out Sold, Disabled, and Blocked units.

---

## Form Fields

| Field | Type | Required | Validation / Behaviour |
|-------|------|----------|------------------------|
| **Tower** | Dropdown | Yes | Lists all towers in the project. Selection filters the Unit dropdown. |
| **Unit** | Dependent dropdown | Yes | Populated based on selected Tower. Shows only Available/Reserved units. Displays typology information alongside unit number. |
| **Transaction ID** | Text input | Yes | Reference number of the offline payment (bank reference, cheque number, etc.). Must not be empty. |
| **Payment Mode** | Dropdown | Yes | Options: **UPI**, **NEFT**, **RTGS**, **Cheque**, **Cash**. Must select one. |
| **Booking Amount** | Numeric input | Yes | The amount received for the booking. Must be greater than zero (₹0). **No validation against expected booking amount** — admin can enter any positive amount. |
| **Transaction Date** | Date picker | Yes | Date the offline transaction occurred. Defaults to **today's date**. Admin can change to a past date if the transaction occurred earlier. |
| **Upload Proof** | File upload | No | Optional. Allows admin to upload supporting documentation (e.g., bank statement, cheque image, payment receipt). |

### Business Rules — Form

- **BR-OUA-04**: All mandatory fields must be filled before the form can be submitted. The Submit button is disabled or shows validation errors if any mandatory field is empty.
- **BR-OUA-05**: Booking Amount has **no server-side validation against the expected booking amount** for the selected unit. Admin can enter any amount > 0. This is a deliberate design decision to accommodate varied offline payment scenarios.
- **BR-OUA-06**: Transaction Date defaults to today but can be backdated. It **cannot** be set to a future date.
- **BR-OUA-07**: The Unit dropdown is **dependent** on the Tower selection — changing the Tower refreshes the Unit list.
- **BR-OUA-08**: The Unit dropdown must display the **typology** alongside the unit number (e.g., "Unit 301 — 2BHK") to help Admin select the correct unit.

---

## Validations at Submit

When Admin clicks Submit, the system performs the following validations:

| Validation | Behaviour on Failure |
|------------|----------------------|
| All mandatory fields populated | Show field-level error messages; block submission |
| Booking Amount > 0 | Show error: "Booking amount must be greater than zero" |
| **Re-check unit availability** | At the moment of submission, the system re-verifies that the selected unit is still Available or Reserved. If another admin or the allocation engine has changed the unit status between form load and submit, show error: "Unit is no longer available" and block submission. |
| Single booking per GHNG | If the GHNG already has an active booking (race condition), show error and block submission |
| Transaction Date not in future | Show error if date is after today |

### Business Rules — Validation

- **BR-OUA-09**: The unit availability re-check at submit time is critical to prevent double-booking in concurrent admin sessions or when an allocation campaign is running simultaneously.
- **BR-OUA-10**: The single-booking-per-GHNG check prevents duplicate bookings even if two admins attempt to assign units to the same registration simultaneously.

---

## System Actions on Successful Assignment

When the form passes all validations and Admin confirms the assignment, the system performs the following actions **atomically** (all-or-nothing):

| # | Action | Detail |
|---|--------|--------|
| 1 | **Create Booking Record (Mavis)** | A new booking record is created in the Mavis system with the unit details, customer details, GHNG, and payment information. |
| 2 | **Update Unit Status** | The selected unit's status changes from Available/Reserved to **Sold** (or **Booked**, per the platform's unit lifecycle). |
| 3 | **Insert Portal Transaction** | A transaction record is created in the portal's payment/transaction table with the offline payment details (amount, mode, reference, date, proof document). |
| 4 | **Create LSQ Activity — Booking Token** | An LSQ (LeadSquared) activity is created for the **Booking Token** event, recording that a booking token payment was received. |
| 5 | **Create LSQ Activity — Booking** | An LSQ activity is created for the **Booking** event, recording the unit booking. |
| 6 | **Create LSQ Activity — Booking Activity** | An LSQ activity is created for the **Booking Activity** event, logging the overall booking action for CRM tracking. |
| 7 | **Update GHNG Status** | The GHNG status is updated from **Registered** to **Booked**. |
| 8 | **Trigger Email Notification** | A booking confirmation email is sent to the customer. |
| 9 | **Trigger WhatsApp Notification** | A booking confirmation WhatsApp message is sent to the customer. |

### Business Rules — System Actions

- **BR-OUA-11**: All system actions (steps 1–9) must execute as a single atomic transaction. If any step fails, the entire operation must roll back — no partial bookings.
- **BR-OUA-12**: The three LSQ activities (Booking Token, Booking, Booking Activity) are created as separate activity records in LeadSquared, each with the appropriate activity type code.
- **BR-OUA-13**: The GHNG status transition is **Registered → Booked**. No intermediate states.
- **BR-OUA-14**: Email and WhatsApp notifications use the customer's registered contact details from the GHNG/registration record.
- **BR-OUA-15**: The portal transaction record must store: amount, payment mode, transaction ID, transaction date, upload proof (if provided), and the admin user who created the record.

---

## Audit Logging

Every offline unit assignment must be logged with:

- Timestamp of the assignment
- Admin user who performed the assignment
- GHNG reference
- Unit assigned (tower + unit number)
- Booking Amount recorded
- Payment Mode and Transaction ID
- Whether proof was uploaded

Audit records are immutable — they cannot be edited or deleted after creation.

---

## Requirements Traceability

| Requirement | Source | Status |
|-------------|--------|--------|
| Assign Unit action in Admin → Customers | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Eligibility: Allocation Status = Registered, no unit allotted | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Eligible units: Available or Reserved only | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Form: Tower dropdown | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Form: Unit dependent dropdown with typology | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Form: Transaction ID (mandatory) | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Form: Payment Mode (UPI/NEFT/RTGS/Cheque/Cash, mandatory) | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Form: Booking Amount (mandatory, no validation against expected) | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Form: Transaction Date (mandatory, default today) | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Form: Upload Proof (optional) | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Validation: mandatory field check | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Validation: re-check unit availability at submit | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Validation: single booking per GHNG | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Validation: amount > 0 | HOABL_Offline_Unit_Assignment.docx | Extracted |
| System: create booking record (Mavis) | HOABL_Offline_Unit_Assignment.docx | Extracted |
| System: update unit status | HOABL_Offline_Unit_Assignment.docx | Extracted |
| System: insert portal transaction | HOABL_Offline_Unit_Assignment.docx | Extracted |
| System: create 3 LSQ activities (Booking Token, Booking, Booking Activity) | HOABL_Offline_Unit_Assignment.docx | Extracted |
| System: update GHNG to Booked | HOABL_Offline_Unit_Assignment.docx | Extracted |
| System: trigger email notification | HOABL_Offline_Unit_Assignment.docx | Extracted |
| System: trigger WhatsApp notification | HOABL_Offline_Unit_Assignment.docx | Extracted |
| Full audit logging | HOABL_Offline_Unit_Assignment.docx | Extracted |

---

## Related Screens

- [[modules/admin-portal/Customers|Customers]] — the Assign Unit action is accessed from the registration table's More menu
- [[modules/admin-portal/Tower-View|Tower View]] — visual inventory showing Available/Reserved/Sold unit status
- [[modules/admin-portal/Inventory-Management|Inventory Management]] — unit details and typology definitions
- [[modules/admin-portal/Typology-Setup|Typology Setup]] — typology configuration displayed in the Unit dropdown
- [[modules/allocation-engine/unit-selection|Unit Selection]] — the online counterpart to this offline assignment flow
- [[modules/admin-portal/Home-Loan-Car-Park-Admin|Home Loan & Car Park — Admin Controls]] — post-booking toggles that may apply after offline assignment
- [[modules/admin-portal/Cancel-Registration|Cancel Registration]] — reverse operation for the registration that precedes this assignment

## BA Notes

> [!NOTE] Inferred — not confirmed in requirements
> The "no validation against expected booking amount" rule (BR-OUA-05) is unusual. This likely accommodates cases where partial payments, negotiated amounts, or combined payments are handled offline. However, it means Admin could enter a token amount (e.g., ₹1) and still complete the booking. This may need a business review.

> [!NOTE] Inferred — not confirmed in requirements
> The document does not specify whether the "Reserved" unit status means reserved-by-admin or reserved-during-allocation. If a unit is Reserved for another customer during an active allocation campaign, assigning it offline could conflict with the allocation flow.

> [!QUESTION]
> What is the expected booking amount for a unit? Is there a minimum booking amount that should be enforced even in offline mode, or is any amount > 0 truly acceptable?

> [!QUESTION]
> Can the Upload Proof file be added later, or is the only opportunity at the time of assignment? If the admin does not have the proof document at hand, can they return to the booking record and attach it afterward?

> [!QUESTION]
> What happens if a unit is Reserved for a specific customer during allocation — can a different admin override that reservation by assigning it offline to another customer?
