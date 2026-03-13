---
title: Home Loan
tags:
  - screen
  - customer-portal
  - homeloan
  - finance
created: 2026-03-10
updated: 2026-03-10
---

# Home Loan

**Route**: `/homeloan`
**Screenshot**: `screenshots/customer-portal/homeloan.png`, `screenshots/customer-portal/homeloan-new-application.png`

## Purpose
Facilitates home loan application or pre-approved loan upload for customers who need financing for their booked units.

## Entry Screen
Two paths presented as cards:

### Path 1: Apply for a New Loan
- Description: "Complete the full application process with eligibility check"
- Leads to Loan Eligibility Check tab

### Path 2: Pre-Approved Loan
- Description: "Upload your sanction letter from the bank and proceed quickly"
- For customers who already have bank sanction letters

## Loan Eligibility Check Tab

### Personal Details Form
| Field | Type | Validation |
|-------|------|------------|
| PAN Number | Text (10 chars) | Required, PAN format |
| Employment Type | Radio: Salaried / Self-Employed | Required |
| Monthly Net Family Income (Rs) | Spinner (min: 20,000, max: 10,00,00,00,000) | Default: 30,000 |
| Monthly Outgoing EMI (Rs) | Spinner (min: 0) | Required |

### Documents Upload
| Document | Accepted Formats | Required |
|----------|-----------------|----------|
| PAN Card | .pdf, .png, .jpg, .jpeg | Yes |
| Aadhaar Card (Front) | .pdf, .png, .jpg, .jpeg | Yes |
| Aadhaar Card (Back) | .pdf, .png, .jpg, .jpeg | Yes |
| Bank Statements (last N months) | .png, .jpg, .jpeg, .pdf, .doc, .docx | Yes |
| ITR/Form 16 (last 2 years) | .png, .jpg, .jpeg, .pdf, .doc, .docx | Yes |
| Salary Slips (last 3 months) | .png, .jpg, .jpeg, .pdf, .doc, .docx | Yes |

### Actions
- **Back** -- return to path selection
- **Submit** -- submit eligibility application

## Loan Offers & Review Tab
- Second tab in the flow
- Appears to require eligibility check submission before offers are displayed
- Expected to show bank loan offers post-eligibility assessment

## Promotional Banner
- "Get Rs 10,000 Off Instantly. Enjoy An Additional Discount Upon Pre-Sanction Loan Letter Approval."
- Indicates incentive for customers who obtain pre-sanction before a deadline

## Business Rules (from Requirements)
- Home loan initiation is a post-booking step
- Home loan tracking continues through the customer journey
- Loan callback requests can be raised via support tickets
