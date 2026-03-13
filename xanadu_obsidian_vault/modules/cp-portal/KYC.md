---
title: CP KYC
type: screen
module: CP Portal
route: /kyc
status: built
created: 2026-03-10
updated: 2026-03-10
---

# CP KYC

## Route
`/kyc`

## Screenshot
![[screenshots/cp-portal/kyc.png]]

## Purpose
The KYC (Know Your Customer) page is the compliance and identity verification screen for Channel Partners. It collects firm details, contact information, additional business details, and KYC documents (PAN Card, GST, MAHA RERA Certificate). This is part of the CP registration and onboarding flow — the CP must complete KYC to become fully operational.

## Requirements Reference
> "CP registration, document submission and compliance"
> — `raw_requirements/initial_project_overview.md`, Channel Partner journey

## Functional Description
1. CP navigates to KYC from the sidebar
2. The form is pre-populated with existing data (firm name, address, contact details)
3. Most fields are disabled/read-only (greyed out) — indicating they were set during registration
4. CP can update the Business Region dropdown and RERA Number
5. CP uploads three KYC documents: PAN Card, GST document, MAHA RERA Certificate
6. Each document has a "Change" option and "View existing" link
7. CP clicks "Submit" to send for review; "Cancel" to discard changes
8. Submit button is disabled until all required fields and documents are provided

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| **Firm Details** | Section header | Green banner |
| Firm Name | Text input (disabled) | Pre-filled: "sudha solutions" |
| Firm Address | Text input (disabled) | Pre-filled: "101, fff" |
| Business Region | Dropdown (combobox) | Editable — allows selecting business region |
| **Contact Details** | Section header | Green banner |
| Growth Partner Owner Name | Text input (disabled) | Pre-filled: "ishaan karnik" |
| Email ID | Text input (disabled) | Pre-filled (masked): "xxxxxxxxxxxxx@gmail.com" |
| Phone Number | Text input (disabled) | Pre-filled: "9820622438" |
| **Additional Details** | Section header | Green banner |
| Pin Code Office | Text input (disabled) | Pre-filled: "400092" |
| PAN Number | Text input (disabled) | Pre-filled: "CKCPK1380C" |
| RERA Number | Text input (editable) | Placeholder: "Enter RERA Number" |
| **KYC Document Upload** | Section header | |
| PAN Card | File upload + View link | "Change" button + "View existing PAN Card" link |
| GST | File upload + View link | "Change" button + "View existing GST document" link |
| MAHA RERA Certificate | File upload + View link | "Change" button + "View existing Rera Certificate" link |
| Cancel | Button | Discards unsaved changes |
| Submit | Button (disabled) | Submits KYC for review — disabled until form is complete |

## Business Rules
- KYC is mandatory for CP activation — dashboard shows "Your KYC is in review" badge
- Firm details (name, address) and contact details (name, email, phone) are set during registration and cannot be edited on this screen
- Business Region and RERA Number are editable post-registration
- Three KYC documents are required: PAN Card, GST document, MAHA RERA Certificate
- KYC goes through a review process (status: "in review") — likely reviewed by Admin
- The term "MAHA RERA" indicates this is specific to Maharashtra Real Estate Regulatory Authority

## Data
- Entities displayed: CP firm profile, contact details, KYC documents
- KYC status lifecycle: Not Submitted → In Review → Approved / Rejected

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Default (In Review) | Form pre-filled, most fields disabled, documents uploaded | ![[screenshots/cp-portal/kyc.png]] |
| Full page | Complete form with all sections visible | ![[screenshots/cp-portal/kyc-full.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| CP registration | initial_project_overview.md | ✅ Yes |
| Document submission and compliance | initial_project_overview.md | ✅ Yes |
| Organization setup | initial_project_overview.md | ⚠️ Partial (firm details present, but no separate org setup screen) |

## Related Screens
- [[Dashboard]] — KYC status badge on dashboard links to this screen
- [[JBP Dashboard]] — JBP may require KYC approval before submission

## BA Notes
> [!NOTE]
> The KYC form uses "Growth Partner Owner Name" terminology, not "CP Owner" or "Channel Partner Owner". This aligns with the "Growth Partner" branding used throughout the CP portal.

> [!NOTE] Inferred — not confirmed in requirements
> The MAHA RERA Certificate requirement suggests this platform is currently scoped for Maharashtra-based real estate operations. If the platform expands to other states, the RERA field may need to be state-configurable.

> [!QUESTION]
> Can a CP operate (create leads, submit JBP) while KYC is "in review", or are those features gated until KYC is approved?
