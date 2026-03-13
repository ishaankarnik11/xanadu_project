---
title: "Cancel Registration — Admin Feature"
type: requirements-extraction
module: admin-portal
source: mind_dump/HOABL_Cancel Registration.docx
status: extracted
created: 2026-03-12
updated: 2026-03-12
---

# Cancel Registration — Admin Feature

## Purpose

This feature allows Admin to **cancel a project registration** (identified by a GHNG) after the ₹999 registration fee has been refunded offline. Cancellation deactivates the project-specific registration while keeping the customer's user account and prospect record fully active. The customer can subsequently re-register for the same project and receive a new GHNG. This feature is scoped exclusively to the **₹999 project registration** — it does not cover unit booking cancellations, milestone payment reversals, or any post-booking operations.

## Source Document

`mind_dump/HOABL_Cancel Registration.docx`

## Requirements Reference

- Admin cancellation of project registration (GHNG) after ₹999 refund
- Scope limited to project registration only, not unit booking
- Eligibility criteria for cancellation
- UI visibility rules for the Cancel Registration button
- Confirmation dialog with warning
- System actions on cancellation (soft deletes, audit)
- Post-cancellation customer experience (re-registration)

---

## Scope Definition

> [!WARNING]
> This feature covers **project registration cancellation only**. It is critical to distinguish this from other cancellation types in the platform.

| Scope | Included? | Notes |
|-------|-----------|-------|
| **₹999 project registration** | Yes | This is the only cancellation type covered by this feature |
| **Unit booking cancellation** | No | A separate process with different rules, financial implications, and milestone handling |
| **Milestone payment reversal** | No | Handled via [[modules/admin-portal/Offline-Milestone-Payment|Offline Milestone Payment]] reversal flow |
| **User account deactivation** | No | The user/prospect remains fully active after registration cancellation |

---

## Eligibility Criteria

A registration is eligible for cancellation only when **all** of the following conditions are met:

| Condition | Rule |
|-----------|------|
| **Valid GHNG** | The registration must have a valid, active GHNG identifier |
| **Only ₹999 paid** | The only payment against this GHNG is the ₹999 registration fee. No additional payments (booking token, milestone payments) have been made. |
| **No active booking** | The registration must not have an active unit booking. Allocation Status must be **Registered** — not Booked, Confirmed, or any post-booking state. |
| **Not already cancelled** | The GHNG must not already be in a Cancelled state |
| **Admin confirms refund handled offline** | The admin must confirm (via the confirmation dialog) that the ₹999 refund has been processed outside the system. The system does not initiate or process the refund. |

### Business Rules — Eligibility

- **BR-CR-01**: The Cancel Registration button is **visible only** when the registration has Allocation Status = **Registered** AND has no active booking. For any other status, the button is hidden or disabled entirely.
- **BR-CR-02**: The system must verify that no payments beyond the ₹999 registration fee exist against the GHNG. If any additional transaction is found (even a failed or reversed one), the cancellation is blocked.
- **BR-CR-03**: A GHNG that has already been cancelled cannot be cancelled again. The button must not appear for cancelled registrations.
- **BR-CR-04**: The refund of ₹999 is handled **entirely offline** — the system does not initiate any refund transaction. The admin is responsible for confirming that the refund has been completed before proceeding.

---

## UI Specification

### Cancel Registration Button

- **Location**: Registration detail view or registration row actions in the [[modules/admin-portal/Customers|Customers]] table
- **Visibility**: Displayed **only** when:
  - Allocation Status = **Registered**
  - No active booking exists for this GHNG
- **State**: Disabled or hidden for all other registration states (Booked, Confirmed, Cancelled, etc.)

### Confirmation Popup

When Admin clicks the Cancel Registration button, a confirmation dialog appears:

| Element | Detail |
|---------|--------|
| **Title** | "Cancel Registration" (or similar) |
| **Warning Message** | Clear warning that this action will **deactivate the GHNG** and the customer will need to re-register with a new GHNG to access the project. |
| **Refund Confirmation** | Statement or checkbox confirming that the ₹999 refund has been handled offline. |
| **Confirm Button** | Proceeds with cancellation |
| **Cancel/Close Button** | Dismisses the dialog without making changes |

### Business Rules — UI

- **BR-CR-05**: The confirmation popup must clearly state that the GHNG will be deactivated. This is a destructive action warning.
- **BR-CR-06**: Admin must explicitly acknowledge the refund has been processed before the Confirm button becomes active (e.g., checkbox or acknowledgement text).

---

## System Actions on Cancellation

When Admin confirms the cancellation, the system performs the following actions:

| # | Action | Detail |
|---|--------|--------|
| 1 | **Cancel Registration Record** | The registration record associated with the GHNG is marked as **Cancelled**. This is a status change, not a hard delete. |
| 2 | **Soft Delete GHNG** | The GHNG identifier is **soft deleted** — it is deactivated and cannot be reused, but the record is retained for audit and historical purposes. |
| 3 | **Soft Delete ₹999 Transaction** | The ₹999 registration payment transaction is **soft deleted** — marked as inactive/cancelled but retained in the transaction history for audit. |
| 4 | **Keep Prospect/User Active** | The customer's prospect record (in LSQ/CRM) and portal user account remain **fully active**. Only the project-specific registration is affected. |
| 5 | **Write Audit Log** | A full audit record is created (see Audit section below). |

### Business Rules — System Actions

- **BR-CR-07**: All deletions are **soft deletes** — no data is permanently removed. The GHNG record, registration record, and ₹999 transaction remain in the database with a cancelled/inactive flag.
- **BR-CR-08**: The customer's user account (login credentials, profile, contact details) is **completely unaffected** by the registration cancellation.
- **BR-CR-09**: The customer's prospect record in LeadSquared/CRM is **completely unaffected** — no LSQ activity is created or modified for the cancellation.
- **BR-CR-10**: If the customer had registrations in other projects, those registrations are **completely unaffected**. Cancellation is project-scoped.

---

## Post-Cancellation Customer Experience

After a registration is cancelled, the following behaviour applies from the customer's perspective:

| Scenario | Behaviour |
|----------|-----------|
| **Customer logs in to portal** | Login works normally — user account is active |
| **Customer navigates to the cancelled project** | The system treats the customer as **not registered** for this project. The customer sees the full registration form (same as a first-time visitor to the project). |
| **Customer re-registers for the same project** | The customer can complete a new ₹999 registration. A **new GHNG** is generated. The old (cancelled) GHNG is not reused. |
| **Customer views registration history** | The cancelled GHNG may or may not be visible in the customer's history (this needs clarification — see BA Notes). |
| **Customer accesses other projects** | No impact. Other project registrations remain active with their original GHNGs. |

### Business Rules — Post-Cancellation

- **BR-CR-11**: Re-registration generates a **new GHNG**. The cancelled GHNG is never reactivated or reused.
- **BR-CR-12**: The system treats a customer with a cancelled registration identically to a customer who has never registered for that project — the full registration flow is presented.
- **BR-CR-13**: The new registration is independent — it has no link to the cancelled GHNG, no carry-forward of any data, and no special treatment.

---

## Audit Logging

Every registration cancellation must be logged with:

- Timestamp of the cancellation
- Admin user who performed the cancellation
- GHNG reference (the cancelled GHNG)
- Project name
- Customer/prospect identifier
- Confirmation that admin acknowledged offline refund
- Previous registration state and new state (Registered → Cancelled)

Audit records are immutable — they cannot be edited or deleted after creation.

---

## Requirements Traceability

| Requirement | Source | Status |
|-------------|--------|--------|
| Admin can cancel project registration | HOABL_Cancel Registration.docx | Extracted |
| Scope: ₹999 registration only, not booking/milestones | HOABL_Cancel Registration.docx | Extracted |
| Keeps user/prospect active after cancellation | HOABL_Cancel Registration.docx | Extracted |
| Deactivates project-specific registration only | HOABL_Cancel Registration.docx | Extracted |
| Allows re-registration with new GHNG | HOABL_Cancel Registration.docx | Extracted |
| Eligibility: valid GHNG | HOABL_Cancel Registration.docx | Extracted |
| Eligibility: only ₹999 paid, no active booking | HOABL_Cancel Registration.docx | Extracted |
| Eligibility: not already cancelled | HOABL_Cancel Registration.docx | Extracted |
| Eligibility: admin confirms refund handled offline | HOABL_Cancel Registration.docx | Extracted |
| UI: Cancel Registration button visible only for Registered + no booking | HOABL_Cancel Registration.docx | Extracted |
| UI: Confirmation popup with GHNG deactivation warning | HOABL_Cancel Registration.docx | Extracted |
| System: cancel registration record | HOABL_Cancel Registration.docx | Extracted |
| System: soft delete GHNG | HOABL_Cancel Registration.docx | Extracted |
| System: soft delete ₹999 transaction | HOABL_Cancel Registration.docx | Extracted |
| System: keep prospect/user active | HOABL_Cancel Registration.docx | Extracted |
| System: audit log | HOABL_Cancel Registration.docx | Extracted |
| Post-cancellation: user sees full registration form | HOABL_Cancel Registration.docx | Extracted |
| Post-cancellation: new GHNG on re-registration | HOABL_Cancel Registration.docx | Extracted |
| Post-cancellation: system treats as not registered | HOABL_Cancel Registration.docx | Extracted |

---

## Related Screens

- [[modules/admin-portal/Customers|Customers]] — the Cancel Registration action is accessed from the registration table
- [[modules/admin-portal/Registration-Config|Registration Config]] — registration rules and configuration that govern the ₹999 registration flow
- [[modules/admin-portal/Offline-Unit-Assignment|Offline Unit Assignment]] — the assignment action that is blocked once a registration is cancelled
- [[modules/customer-portal/Registration|Customer Registration]] — the customer-facing registration flow that the customer re-enters after cancellation

## BA Notes

> [!NOTE] Inferred — not confirmed in requirements
> The document states the ₹999 refund is handled "offline" but does not specify how the admin confirms this. It is assumed there is a checkbox or acknowledgement step in the confirmation dialog, but the exact UI mechanism is not defined in the source.

> [!NOTE] Inferred — not confirmed in requirements
> The document does not specify whether a cancelled registration is visible in the customer's transaction/registration history on the customer portal. It may be hidden entirely or shown with a "Cancelled" badge. This affects customer self-service and transparency.

> [!NOTE] Inferred — not confirmed in requirements
> The document does not mention any LSQ/CRM activity creation for the cancellation event. This may be intentional (since the prospect remains active) or it may be an oversight. CRM teams may need visibility into cancellations for lead management purposes.

> [!QUESTION]
> Is there a time limit for registration cancellation? For example, can a registration that has been active for 6 months (but never progressed to booking) still be cancelled, or is there a window?

> [!QUESTION]
> Does the cancelled GHNG appear in admin reporting and analytics? If so, under what category — Cancelled Registrations in the stat cards on the [[modules/admin-portal/Customers|Customers]] page?

> [!QUESTION]
> If a customer re-registers after cancellation, is there any system-level link between the old (cancelled) GHNG and the new GHNG for audit/traceability purposes, or are they completely independent records?

> [!QUESTION]
> Should an LSQ activity be created upon cancellation to maintain CRM history? The current specification does not include this, but it may be operationally important.
