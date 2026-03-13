---
title: "Buyer Journey — Detailed Flow"
type: requirements-extraction
module: customer-portal
source: "mind_dump/buyer journy.docx"
status: extracted
created: 2026-03-12
updated: 2026-03-12
---

# Buyer Journey — Detailed Flow

## Purpose

This document captures the complete buyer journey through the HOABL/Xanadu real estate platform, extracted from the mind-dump source material. It traces every stage from initial project discovery through post-booking document management, specifying business rules, integration points, field-level requirements, and notification triggers at each step.

This journey complements the screen-level documentation in [[registration]], [[allotment]], and [[homeloan]], and aligns with the end-to-end flow documented in [[E2E-CUSTOMER-JOURNEY]].

---

## Landing Page (Public, Registration Phase)

### Overview

The customer arrives on the project's dedicated domain and sees project details including images, map, and amenities. The primary call-to-action is **"Register Interest."**

### Business Rules

- Each project has its own domain (one domain per project).
- Landing page content is managed via **Strapi CMS** with phase-aware components — the CTA and visible sections change depending on the current project phase (Registration, Pre-Booking, Booking).
- The landing page is publicly accessible; no authentication is required to view project details.

### Integrations

| System | Role |
|--------|------|
| Strapi CMS | Content delivery for project images, map, amenities, and phase-driven CTA |

> [!NOTE] Inferred — not confirmed in requirements
> The "one domain per project" model implies DNS or subdomain provisioning as part of [[Project-Setup]] in the Admin Portal. The exact mechanism (subdomain vs. separate domain) is not specified in the source.

---

## Authentication (OTP-Based Login / NRI Support)

### Overview

When the customer clicks "Register" or "Login," the system prompts for a mobile number (India country code) or, if the **NRI toggle** is activated, an email address. A one-time password (OTP) is sent for verification.

### Business Rules

- Default authentication channel is **SMS OTP** to the Indian mobile number.
- NRI customers authenticate via **email address** instead of mobile number.
- Fallback delivery: if primary SMS fails, the system retries via email/SMS.
- **Kaleyra** handles WhatsApp notification delivery throughout the journey.

### Integrations

| System | Role |
|--------|------|
| Kaleyra | SMS OTP delivery, WhatsApp notifications |
| Email service | Fallback OTP delivery, NRI primary channel |

---

## Lead Check & Prefill

### Overview

On successful OTP verification, the system performs a real-time check against the CRM to determine whether the customer already exists as a lead.

### Business Rules

- System queries **LeadSquared** and **Dynamics 365 (D365)** using the verified mobile number or email.
- **If found**: fetch the existing lead profile and pre-populate the registration form.
- **If not found**: create a new lead record via API before proceeding.

### Integrations

| System | Role |
|--------|------|
| LeadSquared | Lead lookup and creation via API |
| Dynamics 365 (D365) | Lead lookup and creation via API |

> [!NOTE] Inferred — not confirmed in requirements
> It is unclear whether LeadSquared and D365 are queried in parallel or whether one is the primary system with the other as a sync target. The source mentions both but does not specify priority or conflict resolution between the two CRMs.

---

## Registration Form (Comprehensive, Auto-Save)

### Overview

The registration form is presented as a **multi-step form** with real-time validation, auto-completion, and dynamic fields that change based on whether the customer is an Indian National or NRI.

### Field Specifications

#### Personal Details

| Field | Required | Notes |
|-------|----------|-------|
| First Name | Yes | |
| Last Name | Yes | |

#### Contact Details

| Field | Required | Notes |
|-------|----------|-------|
| Mobile | Yes | Auto-populated from OTP verification |
| Email | Yes | |

#### Address Details

| Field | Required | Notes |
|-------|----------|-------|
| Current Address | Yes | |
| PIN Code | Yes | Auto-populates State, City, and Suburb |
| State | Auto | Derived from PIN Code |
| City | Auto | Derived from PIN Code |
| Suburb | Auto | Derived from PIN Code |
| Office PIN Code | Yes | |

#### KYC Details

| Field | Required | Notes |
|-------|----------|-------|
| PAN | Yes | With image upload capability |
| Aadhaar | Yes | Image upload is optional |

#### Employment Details

| Field | Required | Notes |
|-------|----------|-------|
| Designation | Yes | |
| Employment Status | Yes | |
| Occupation | Yes | |
| Marital Status | Yes | |
| Company Name | Yes | |

#### Preferences

| Field | Required | Notes |
|-------|----------|-------|
| Typology | No | Options: 1 BHK, 2 BHK, 3 BHK |
| Budget Bands | No | Configurable ranges |
| Source Attribution | No | Partner-ID, Facebook, Instagram, Direct Call, Loyalty, Referral |

### Business Rules

- **Auto-save** drafts every 30 seconds, keyed to the customer's mobile number.
- Drafts persist across sessions — a returning customer resumes from where they left off.
- **Conflict handling**: if a draft conflicts with a more recent submission, the system must resolve or prompt.
- **PIN Code auto-completion**: entering a valid PIN Code auto-fills State, City, and Suburb fields.
- **NRI/Non-NRI dynamic fields**: the form adapts field visibility and validation based on the nationality toggle.

### Integrations

| System | Role |
|--------|------|
| PIN Code lookup service | Auto-populate State/City/Suburb from PIN |
| LeadSquared / D365 | Pre-fill from existing lead data |

---

## Registration Number & Confirmation

### Overview

On final form submission, the system generates a unique **Registration ID** and produces a PDF confirmation document.

### Business Rules

- Registration ID follows a **configurable format** (observed format: `GHNG-{10-digit}`, e.g., `GHNG-1000008368`).
- Sub-registrations for multiple Typology selections use the format `GHNG-{10-digit}-{letter}` (e.g., `GHNG-1000008368-A`).
- A PDF confirmation is generated and attached to all notification channels.
- The confirmation screen displays **"Next Steps"** to guide the customer forward.

### Notifications Triggered

| Channel | Mechanism | Content |
|---------|-----------|---------|
| Email | Attachment | Registration PDF confirmation |
| WhatsApp | Kaleyra | Registration confirmation message |
| SMS | Kaleyra | Registration confirmation message |

### Related Screens

- [[registration]] — displays the confirmation with Registration ID and Next Steps diagram.
- [[dashboard-home]] — registration appears in the dashboard registration table.

---

## Pre-Booking Phase

### Overview

When an Admin changes the project phase (via [[Config]] or [[Project-Setup]]), the landing page CTA switches from "Register Interest" to **"Prebook Now."** Payment is not yet enabled at this stage.

### Business Rules

- Phase transition is controlled by the Admin Portal — it is not time-triggered.
- A **countdown timer** appears on the landing page showing when the payment window will open.
- Customers who registered during the Registration phase retain their Registration ID and can proceed to Pre-Booking without re-registering.

> [!NOTE] Inferred — not confirmed in requirements
> The source says "Admin flips the project phase" but does not specify which Admin screen controls this. Based on the Admin Portal structure, this is likely managed via [[Config]] or [[Project-Setup]].

---

## Active Booking & Payment

### Overview

When the booking window opens, the payment button becomes enabled. The customer selects from one or more **token-amount options** and proceeds to pay through the integrated payment gateway.

### Business Rules

- Payment gateways: **Easebuzz** and/or **Razorpay** (customer may have a choice or the gateway may be project-configured).
- Before payment is processed, a **CIBIL Check** is triggered:
  - Uses the customer's **PAN** to call the **Equifax API**.
  - Fetches the CIBIL score.
  - Score is stored internally and synced back to **LeadSquared** and **D365**.
- Customer must review and accept **Terms & Conditions** before clicking "Pay."
- Booking is confirmed only after successful payment within the configured confirmation window (countdown timer on [[allotment]] screen).

### Integrations

| System | Role |
|--------|------|
| Easebuzz | Payment gateway |
| Razorpay | Payment gateway |
| Equifax API | CIBIL score check using PAN |
| LeadSquared | CIBIL score sync |
| D365 | CIBIL score sync |

### Related Screens

- [[allotment]] — unit selection and booking interface with countdown timer.
- [[payment-schedule]] — milestone-based payment breakdown.

---

## Booking Confirmation

### Overview

On successful payment, the system displays a success message, generates a **booking PDF**, and dispatches confirmation across all channels.

### Business Rules

- Lead status transitions from **"Registered"** to **"Booked"** in the CRM.
- The payment record is linked to the original **Registration ID** — no new ID is generated at booking.
- Booking PDF includes the transaction receipt and registration form details.

### Notifications Triggered

| Channel | Mechanism | Content |
|---------|-----------|---------|
| Email | Attachment | Booking PDF + receipt |
| WhatsApp | Kaleyra | Booking confirmation + receipt |
| SMS | Kaleyra | Booking confirmation |

### Related Screens

- [[dashboard-home]] — registration status changes to "Booked" with unit details.
- [[allotment]] — registration card shows "Booked" badge with green check.

---

## Post-Payment Document Upload (Home Loan Support)

### Overview

Immediately after payment confirmation, the customer is presented with the **Home Loan Support** page for document upload. The required documents vary based on employment type.

### Document Requirements — Salaried

| Document | Required | Notes |
|----------|----------|-------|
| PAN | Yes | |
| Aadhaar | Yes | |
| Bank Statements | Yes | Last 12 months |
| Salary Slips | Yes | Last 3 months |
| ITR / Form 16 | Yes | Last 3 years |

### Document Requirements — Self-Employed

| Document | Required | Notes |
|----------|----------|-------|
| PAN | Yes | |
| Aadhaar | Yes | |
| Bank Statements | Yes | Last 12 months |
| Salary Slips | Yes | Last 3 months |
| ITR / Form 16 | Yes | Last 3 years |
| CA-certified Balance Sheets | Yes | Last 3 years |
| CA-certified Profit & Loss Statements | Yes | Last 3 years |

### Business Rules

- Upload interface includes **progress bars** for each file.
- Uploaded files are **auto-shared** with **EasyLoan / EL SFDC** for pre-sanction processing.
- This step is presented immediately after payment but is not a blocking gate — the customer can return later to complete uploads.

### Integrations

| System | Role |
|--------|------|
| EasyLoan (EL SFDC) | Document forwarding for pre-sanction assessment |

### Related Screens

- [[homeloan]] — the full home loan application interface with two paths (new application vs. pre-approved loan upload).

> [!NOTE] Inferred — not confirmed in requirements
> The source lists Salary Slips as required for Self-Employed customers as well (inheriting "Above +" from the Salaried list). This may be an error in the source — salary slips are typically not applicable to self-employed individuals. Flagged for clarification.

---

## Post-Booking Access & Tracking

### Overview

After booking, the customer can log in at any time using the same mobile number or email to view or edit their registration and booking details.

### Business Rules

- Edits to registration or booking details **preserve the original Registration ID** — no new ID is generated on update.
- Any change to customer details triggers **Email and WhatsApp notifications**.
- The portal surfaces additional post-booking information as it becomes available:
  - **Loan pre-sanction letters** (PDF) — displayed when received from EasyLoan/EL SFDC.
  - **Countdown to Allocation Day** — visible on the [[dashboard-home]] and [[allotment]] screens.
  - **Overall application status** — consolidated view of registration, booking, KYC, and loan status.

### Related Screens

- [[dashboard-home]] — primary hub for registration/booking overview and status tracking.
- [[allotment]] — unit details and payment actions for booked registrations.
- [[homeloan]] — loan offer review and pre-sanction letter access.
- [[kyc-add-applicants]] — post-booking KYC and applicant management.
- [[work-progress]] — construction progress tracking.

---

## Integration Summary

| External System | Journey Stages | Purpose |
|-----------------|---------------|---------|
| Strapi CMS | Landing Page | Project content management, phase-aware CTAs |
| Kaleyra | Authentication, Registration Confirmation, Booking Confirmation, Post-Booking | SMS, WhatsApp OTP and notifications |
| LeadSquared | Lead Check, Registration, Booking, CIBIL | Lead management, profile sync, score storage |
| Dynamics 365 (D365) | Lead Check, Registration, Booking, CIBIL | Lead management, profile sync, score storage |
| Equifax | Active Booking | CIBIL score retrieval via PAN |
| Easebuzz | Active Booking | Payment gateway |
| Razorpay | Active Booking | Payment gateway |
| EasyLoan (EL SFDC) | Post-Payment Document Upload | Document forwarding for loan pre-sanction |
| PIN Code service | Registration Form | Address auto-completion |

---

## Journey Stage Summary

```
Landing Page → Authentication (OTP) → Lead Check & Prefill
  → Registration Form (Auto-Save) → Registration Confirmation
  → Pre-Booking Phase → Active Booking & Payment (CIBIL Check)
  → Booking Confirmation → Post-Payment Document Upload
  → Post-Booking Access & Tracking
```
