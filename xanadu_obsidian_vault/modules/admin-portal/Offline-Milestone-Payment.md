---
title: "Offline Milestone Payment — Maker-Checker Flow"
type: requirements-extraction
module: admin-portal
source: mind_dump/Offline Milestone Payment.docx
status: extracted
created: 2026-03-12
updated: 2026-03-12
---

# Offline Milestone Payment — Maker-Checker Flow

## Purpose

This feature enables recording and verification of **offline milestone payments** — payments made outside the online payment gateway (e.g., bank transfers, cheques, demand drafts, cash). It implements a **Maker-Checker** workflow where customers or admins can submit offline payment records and a separate admin role reviews and approves them. Only the **Principal** component of a milestone can be paid offline; **GST must be paid online**. The feature integrates with LeadSquared (LSQ) for CRM activity tracking upon approval.

## Source Document

`mind_dump/Offline Milestone Payment.docx`

## Requirements Reference

- Three actor roles: Customer (submit), Admin Checker (review/approve/reject/reverse), Admin Maker (direct entry)
- Principal-only offline payment; GST online-only
- Payment modes: NEFT/RTGS/IMPS, UPI, Cheque, DD, Cash, Other
- Full data model for offline payment records
- Status lifecycle: Verification Pending → Approved/Rejected, with Reversal and Re-verification paths
- Customer submission and tracking flow
- Admin checker approval/rejection/reversal flow
- Admin direct entry (Maker) flow
- LSQ integration on approval

---

## Actors

| Actor | Role | Capabilities |
|-------|------|-------------|
| **Customer** | Submitter | Submit offline payment details for verification; track status; edit and resubmit rejected payments |
| **Admin Checker** | Reviewer | Review submitted payments; approve or reject with comments; reverse previously approved payments |
| **Admin Maker** | Direct entry | Enter offline payments directly in approved state — bypasses verification. Only for Booked registrations. |

---

## Constraints

> [!WARNING]
> Only the **Principal** component of a milestone payment can be processed offline. GST must always be paid through the online payment gateway. This is a hard constraint — the system must not allow GST to be recorded as an offline payment.

---

## Payment Modes

The following payment modes are supported for offline milestone payments:

| Mode | Description |
|------|-------------|
| **NEFT/RTGS/IMPS** | Bank electronic fund transfers |
| **UPI** | Unified Payments Interface |
| **Cheque** | Physical cheque |
| **DD** | Demand Draft |
| **Cash** | Cash payment |
| **Other** | Any other payment method not covered above |

---

## Data Model — Offline Payment Record

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| **Project** | Reference | Yes | The project the payment belongs to |
| **GHNG** | Reference | Yes | The GHNG registration identifier |
| **Unit** | Reference | Yes | The booked unit |
| **Milestone** | Reference | Yes | The specific milestone being paid (e.g., "On Booking", "Slab 1", etc.) |
| **Payment Type** | Enum | Yes | **Full** (pays entire milestone outstanding) or **Partial** (pays a portion) |
| **Amount** | Currency | Yes | The payment amount in ₹ (must be > 0, must not exceed milestone outstanding for Full type) |
| **Transaction Date** | Date | Yes | Date the offline transaction occurred |
| **Payment Method** | Enum | Yes | One of: NEFT/RTGS/IMPS, UPI, Cheque, DD, Cash, Other |
| **Reference Number** | Text | Yes | Bank reference number, cheque number, DD number, UPI transaction ID, or other identifier |
| **Proof Documents** | File upload(s) | Yes | Supporting documentation — **mandatory**, **multiple files allowed** (bank statement, cheque copy, receipt, etc.) |
| **Remarks** | Text | No | Free-text remarks by the submitter |
| **Status** | Enum | System | Current status in the verification lifecycle (see Status Model below) |
| **Admin Comments** | Text | System | Comments added by Admin Checker on approval, rejection, or reversal |

### Business Rules — Data

- **BR-OMP-01**: Proof Documents are **mandatory** — the form cannot be submitted without at least one proof document uploaded.
- **BR-OMP-02**: Multiple proof documents can be uploaded per payment record.
- **BR-OMP-03**: Reference Number must be unique per payment record — it serves as the external transaction identifier.
- **BR-OMP-04**: Amount must be greater than zero.
- **BR-OMP-05**: For **Full** payment type, the Amount should equal the milestone's outstanding Principal amount. For **Partial** payment type, the Amount can be any value > 0 up to the milestone's outstanding Principal.

---

## Status Model

The offline payment record follows this status lifecycle:

```
                                    ┌──────────────────┐
                                    │                  │
                                    ▼                  │
┌────────────────────┐    ┌──────────────┐    ┌───────────────────┐
│ Verification       │───►│   Rejected   │───►│ Reverification    │
│ Pending            │    │              │    │                   │
└────────┬───────────┘    └──────────────┘    └───────┬───────────┘
         │                                            │
         │                                            │
         ▼                                            ▼
┌────────────────────┐                       (loops back to
│   Approved         │                        Verification Pending
└────────┬───────────┘                        logic)
         │
         │
         ▼
┌────────────────────┐
│ Reversed /         │
│ Rejected Approved  │
└────────────────────┘
```

### Status Definitions

| Status | Description | Transitions From | Transitions To |
|--------|-------------|------------------|----------------|
| **Verification Pending** | Payment submitted by customer or resubmitted after rejection; awaiting admin review | (initial state), Reverification | Approved, Rejected |
| **Rejected** | Admin Checker has rejected the payment with mandatory comments | Verification Pending | Reverification (when customer edits and resubmits) |
| **Reverification** | Customer has edited a previously rejected payment and resubmitted for review | Rejected | Verification Pending (re-enters the review queue) |
| **Approved** | Admin Checker has approved the payment; milestone is updated; entry is locked | Verification Pending | Reversed / Rejected Approved |
| **Reversed / Rejected Approved** | Admin Checker has reversed a previously approved payment | Approved | (terminal state) |

### Business Rules — Status

- **BR-OMP-06**: A payment in **Verification Pending** status can only transition to **Approved** or **Rejected**.
- **BR-OMP-07**: A **Rejected** payment can be edited by the customer and resubmitted, which moves it to **Reverification** and then back into the review queue.
- **BR-OMP-08**: An **Approved** payment is **locked** — the customer cannot edit it. Only an Admin Checker can reverse it.
- **BR-OMP-09**: Rejection **requires mandatory Admin Comments** explaining the reason for rejection. The system must not allow rejection without comments.
- **BR-OMP-10**: Reversal of an approved payment moves the status to **Reversed / Rejected Approved**. This is a terminal state — no further transitions are possible.

---

## Customer Flow

### Submitting an Offline Payment

1. Customer navigates to the milestone payment section of their booked unit
2. Customer selects **Pay** for a specific milestone
3. Customer chooses **Offline** payment option (as opposed to Online)
4. Customer fills in the offline payment form:
   - Selects Payment Type (Full or Partial)
   - Enters Amount
   - Selects Payment Method
   - Enters Reference Number
   - Enters Transaction Date
   - Uploads Proof Documents (mandatory, one or more)
   - Optionally enters Remarks
5. Customer clicks **Submit for Verification**
6. Payment record is created with status **Verification Pending**

### Tracking Payment Status

7. Customer can view the status of their submitted offline payment on the milestone payment screen
8. Status is displayed alongside the payment record (Verification Pending, Rejected, Approved, etc.)

### Handling Rejection

9. If the payment is **Rejected**, the customer sees the Admin Comments explaining why
10. Customer can **edit** the payment details (correct the reference number, upload additional proof, change the amount, etc.)
11. Customer clicks **Resubmit for Verification**
12. Payment status moves to **Reverification** and re-enters the admin review queue

### On Approval

13. When the payment is **Approved**, the milestone is updated with the payment
14. The payment entry is **locked** — the customer can no longer edit it
15. The customer sees the updated milestone status (paid/partially paid)

### Business Rules — Customer Flow

- **BR-OMP-11**: The customer can only submit offline payments for milestones that have an outstanding Principal balance.
- **BR-OMP-12**: The customer can only edit a payment that is in **Rejected** status. Payments in Verification Pending, Approved, or Reversed states cannot be edited by the customer.
- **BR-OMP-13**: On resubmission after rejection, the customer must upload proof documents again (or the system retains the previously uploaded proofs — this needs clarification).

---

## Admin Checker Flow

### Reviewing Payments

1. Admin Checker navigates to the **Transactions** screen in the Admin Portal
2. Admin Checker selects the **Offline Payments** tab
3. The tab displays a list of all offline payment records with filters:
   - Filter by **Status** (Verification Pending, Rejected, Approved, Reversed, etc.)
   - Filter by other criteria (Project, GHNG, date range, etc.)
4. Admin Checker clicks on a specific payment record to review it

### Approving a Payment

5. Admin Checker reviews the payment details, proof documents, and reference number
6. Admin Checker clicks **Approve**
7. On approval, the following actions occur:
   - The milestone is updated with the payment (outstanding reduced by the approved amount)
   - An **LSQ BA2 activity** is created or updated (see LSQ Integration below)
   - The payment status changes to **Approved**
   - The payment entry is **locked** from further edits

### Rejecting a Payment

8. Admin Checker reviews the payment and determines it should be rejected
9. Admin Checker enters **mandatory comments** explaining the rejection reason
10. Admin Checker clicks **Reject**
11. Payment status changes to **Rejected**
12. The customer is notified and can see the rejection comments

### Reversing an Approved Payment

13. Admin Checker locates a previously approved payment that needs to be reversed (e.g., cheque bounced, incorrect approval)
14. Admin Checker clicks **Reverse** on the approved payment record
15. Payment status changes to **Reversed / Rejected Approved**
16. The milestone outstanding is **restored** (the previously credited amount is added back to outstanding)

### Business Rules — Admin Checker Flow

- **BR-OMP-14**: Admin Checker can only approve or reject payments in **Verification Pending** status.
- **BR-OMP-15**: Rejection **requires mandatory comments** — the Reject action is blocked until comments are entered.
- **BR-OMP-16**: Reversal is only available for payments in **Approved** status.
- **BR-OMP-17**: On reversal, the milestone outstanding must be recalculated to reflect the removal of the reversed payment amount.
- **BR-OMP-18**: On approval, the milestone is updated **immediately** — the payment is reflected in the customer's milestone view in real time.

---

## Admin Maker (Direct Entry) Flow

### Purpose

The Admin Maker flow allows an admin to **directly enter an offline payment as Approved** — bypassing the customer submission and verification steps entirely. This is used when the admin has confirmed receipt of funds and wants to record the payment without waiting for customer submission.

### Eligibility

- Only available for registrations with Allocation Status = **Booked**
- Admin must have the Maker role/permission

### Flow

1. Admin Maker navigates to the payment management section for a specific booked registration
2. Admin Maker selects a **milestone** from the registration's payment schedule
3. The system displays the milestone's **outstanding Principal amount**
4. Admin Maker enters the payment details:
   - Amount (within the outstanding amount)
   - Payment Method
   - Reference Number
   - Transaction Date
   - Proof Documents (mandatory)
   - Remarks (optional)
5. Admin Maker clicks **Add & Approve**
6. The payment record is created directly in **Approved** status — no verification step
7. The milestone is updated immediately with the payment
8. An **LSQ BA2 activity** is created or updated (see LSQ Integration below)

### Business Rules — Admin Maker

- **BR-OMP-19**: Admin Maker can only create direct entries for **Booked** registrations. Registrations in Registered, Cancelled, or other states are not eligible.
- **BR-OMP-20**: The direct entry bypasses the verification queue — the payment goes directly to Approved status.
- **BR-OMP-21**: Proof Documents are mandatory even for admin direct entry.
- **BR-OMP-22**: An Admin Checker can still **reverse** a payment created by Admin Maker, using the same reversal flow described above.
- **BR-OMP-23**: The Add & Approve action must log which admin user created the entry, distinguishing it from customer-submitted approved payments in the audit trail.

---

## LSQ Integration

### On Approval

When an offline payment is approved (either via the checker flow or admin direct entry):

- A **BA2 activity** is created or updated in LeadSquared
- The BA2 activity records the payment details (amount, milestone, date, reference)
- If a BA2 activity already exists for the lead, the **same cumulative field is appended** with the new payment information (not overwritten)

### On Reversal

> [!WARNING]
> **Reversal limitation**: When a BA2 activity field has been appended with payment data, the system **cannot cleanly remove** a specific payment entry from the appended field. The BA2 activity uses a cumulative append model, and there is no mechanism to selectively delete an entry from the middle of the appended text.

| Scenario | LSQ Behaviour |
|----------|---------------|
| First payment approved | New BA2 activity created with payment data |
| Subsequent payment approved | Existing BA2 activity's cumulative field **appended** with new payment data |
| Payment reversed | **Cannot cleanly remove** the reversed entry from the BA2 appended field. The reversal is noted but the original append remains. |

### Business Rules — LSQ

- **BR-OMP-24**: LSQ BA2 activity is created/updated **only on approval**, not on submission or rejection.
- **BR-OMP-25**: The BA2 cumulative field uses an **append-only** model — each approval adds to the existing field value.
- **BR-OMP-26**: On reversal, the system should add a **reversal note** to the BA2 field (appending "REVERSED: {details}") rather than attempting to remove the original entry. This is a known limitation of the LSQ integration.

---

## Edge Cases

| Edge Case | Expected Behaviour |
|-----------|--------------------|
| **Customer submits duplicate payment for same milestone** | System should warn or prevent duplicate submissions with the same Reference Number. If different reference numbers, both can exist as separate payment records. |
| **Admin approves payment but milestone was already fully paid** | The system should validate that the milestone has outstanding Principal before approval. If outstanding is zero, block approval. |
| **Cheque bounces after approval** | Admin Checker uses the **Reverse** action to reverse the approved payment, restoring milestone outstanding. |
| **Customer uploads invalid/unreadable proof** | Admin Checker rejects the payment with comments requesting clearer documentation. Customer edits and resubmits. |
| **Partial payment followed by Full payment** | If a milestone has partial outstanding after a previous partial payment, a "Full" payment type should equal the remaining outstanding, not the original milestone amount. |
| **Admin Maker enters amount exceeding outstanding** | System should validate that the entered amount does not exceed the milestone's outstanding Principal. |
| **Multiple offline payments for the same milestone** | Allowed — each creates a separate payment record. The milestone outstanding is reduced by each approved amount. |
| **GST payment attempted offline** | System must block this — GST can only be paid online. The offline form should not present GST as a payable component. |

---

## Audit Logging

Every offline payment action must be logged:

| Action | Logged Data |
|--------|-------------|
| **Customer submission** | Timestamp, customer ID, GHNG, milestone, amount, payment method, reference number |
| **Admin approval** | Timestamp, admin user, GHNG, milestone, amount approved, admin comments |
| **Admin rejection** | Timestamp, admin user, GHNG, milestone, rejection reason (mandatory comments) |
| **Customer resubmission** | Timestamp, customer ID, GHNG, milestone, changes made from original submission |
| **Admin reversal** | Timestamp, admin user, GHNG, milestone, amount reversed, reversal reason |
| **Admin direct entry** | Timestamp, admin user, GHNG, milestone, amount, payment method, reference number, marked as "Direct Entry" |

All audit records are immutable — they cannot be edited or deleted after creation.

---

## Requirements Traceability

| Requirement | Source | Status |
|-------------|--------|--------|
| Three actor roles (Customer, Admin Checker, Admin Maker) | Offline Milestone Payment.docx | Extracted |
| Principal-only offline; GST must be online | Offline Milestone Payment.docx | Extracted |
| Payment modes: NEFT/RTGS/IMPS, UPI, Cheque, DD, Cash, Other | Offline Milestone Payment.docx | Extracted |
| Data model: Project, GHNG, Unit, Milestone, Payment Type, Amount, Date, Method, Reference#, Proof, Remarks, Status, Admin Comments | Offline Milestone Payment.docx | Extracted |
| Status: Verification Pending → Rejected → Reverification → Approved | Offline Milestone Payment.docx | Extracted |
| Status: Approved → Reversed/Rejected Approved | Offline Milestone Payment.docx | Extracted |
| Customer flow: submit offline details → track → resubmit on rejection → locked on approval | Offline Milestone Payment.docx | Extracted |
| Proof documents mandatory, multiple allowed | Offline Milestone Payment.docx | Extracted |
| Admin checker: Offline Payments tab on Transactions screen, filter by status | Offline Milestone Payment.docx | Extracted |
| Admin checker: Approve updates milestone + LSQ posting | Offline Milestone Payment.docx | Extracted |
| Admin checker: Reject with mandatory comments | Offline Milestone Payment.docx | Extracted |
| Admin checker: Reverse approved payments | Offline Milestone Payment.docx | Extracted |
| Admin Maker: direct entry for Booked registrations only | Offline Milestone Payment.docx | Extracted |
| Admin Maker: select milestone, view outstanding, enter details | Offline Milestone Payment.docx | Extracted |
| Admin Maker: Add & Approve (directly approved) | Offline Milestone Payment.docx | Extracted |
| LSQ: BA2 activity created/updated on approval | Offline Milestone Payment.docx | Extracted |
| LSQ: cumulative field appended on subsequent approvals | Offline Milestone Payment.docx | Extracted |
| LSQ: reversal limitation — cannot cleanly remove from appended field | Offline Milestone Payment.docx | Extracted |
| Full audit logging for all actions | Offline Milestone Payment.docx | Extracted |

---

## Related Screens

- [[modules/admin-portal/Customers|Customers]] — registration listing where Booked registrations are accessible
- [[modules/admin-portal/Home-Loan-Car-Park-Admin|Home Loan & Car Park — Admin Controls]] — toggles that affect FAV and milestone amounts, which in turn affect outstanding balances for offline payments
- [[modules/admin-portal/Offline-Unit-Assignment|Offline Unit Assignment]] — creates the initial booking that makes a registration eligible for milestone payments
- [[modules/payments/Milestone-Payments|Milestone Payments]] — the online milestone payment counterpart
- [[modules/customer-portal/allotment|Customer Allotment]] — customer view of milestones and payment options (online vs offline)
- [[modules/admin-portal/Cancel-Registration|Cancel Registration]] — cancellation that would make a registration ineligible for further payments

## BA Notes

> [!NOTE] Inferred — not confirmed in requirements
> The document does not specify whether the Admin Maker and Admin Checker are the same user or must be different users. A strict Maker-Checker model requires **segregation of duties** — the person who creates the entry should not be the person who approves it. However, since the Maker flow bypasses verification entirely ("Add & Approve"), this segregation may not apply. Clarification is needed on whether Admin Maker and Admin Checker are role-based permissions and whether an admin can hold both roles.

> [!NOTE] Inferred — not confirmed in requirements
> The "Reverification" status appears to be a transitional label for the customer's edited-and-resubmitted payment. It likely re-enters the "Verification Pending" queue from the Admin Checker's perspective. The distinction may be purely for the customer's tracking visibility.

> [!NOTE] Inferred — not confirmed in requirements
> The document states GST must be paid online but does not clarify what happens if a customer pays the full milestone amount (Principal + GST) offline via bank transfer. Does the system split the payment? Or must the customer always make two separate payments — one offline for Principal, one online for GST?

> [!WARNING]
> The LSQ BA2 append-only limitation is a known technical constraint. If payments are reversed after being appended to BA2, the CRM data will contain stale/incorrect entries. Operations teams relying on LSQ data should be aware that the BA2 cumulative field may include reversed payments that are annotated but not removed.

> [!QUESTION]
> On rejection, can the customer change the milestone (e.g., they originally submitted against "Slab 1" but it was actually for "On Agreement")? Or can they only edit the payment details while keeping the same milestone reference?

> [!QUESTION]
> What notifications are sent to the customer on approval, rejection, and reversal? The source document does not specify email/WhatsApp/push notification triggers for offline payment status changes.

> [!QUESTION]
> For Admin Maker direct entry, is there a monetary limit or approval hierarchy? For example, can any admin with Maker permission directly approve a ₹50,00,000 payment, or is there a threshold that requires additional authorization?

> [!QUESTION]
> How does the system handle the scenario where an Admin Checker reverses a payment, but the customer has already paid subsequent milestones based on the updated outstanding? Reversal would increase the current milestone's outstanding, potentially creating an underpayment situation across the schedule.
