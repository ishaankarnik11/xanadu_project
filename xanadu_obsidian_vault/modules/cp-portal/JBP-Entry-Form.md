---
title: JBP Entry Form
type: screen
module: CP Portal
route: /jbp (sub-screen)
status: built
created: 2026-03-10
updated: 2026-03-10
---

# JBP Entry Form

## Route
`/jbp` → "Add New JBP Entry" button (sub-screen, same route)

## Screenshot
![[screenshots/cp-portal/jbp-add-entry.png]]

## Purpose
The JBP Entry Form is a detailed planning questionnaire where Channel Partners commit to their sales activities, investment, manpower, and booking targets for a specific JBP cycle. This is the core data-capture form for the Joint Business Plan feature.

## Requirements Reference
> "JBP planning"
> — `raw_requirements/initial_project_overview.md`, Channel Partner journey

## Functional Description
1. CP clicks "Add New JBP Entry" from the JBP Dashboard
2. Form title shows the cycle name (e.g., "JBP Form - test_10_03_2026")
3. "Last updated: Not saved" indicator shows save status
4. CP fills in 14 mandatory questions covering business commitments
5. "Back to Dashboard" link returns to JBP Dashboard without saving
6. "Submit" button submits the JBP entry for the cycle

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Back to Dashboard | Link | Returns to JBP Dashboard |
| Form title | Text | "JBP Form - {cycle_name}" |
| Last updated | Text | Shows "Not saved" or last save timestamp |
| 1. Brokerage to be Earned | Dropdown (combobox) | Required — select brokerage tier |
| 2. Net Booking commitment (Units) | Number input (disabled initially) | Required — auto-populated based on brokerage selection ("Select Brokerage" placeholder) |
| 3. Manpower deployment | Slider + Number input | Required — slider with increase/decrease buttons, min value appears to be 1 |
| 4. Activities for launch | Checkbox group (15 options) | Required — multi-select: Tele-calling, WhatsApp Blast, Email Blast, SMS Blast, Personal Connect Calling, Digital, Portal Listing, Expo, Society Activity, Corporate Activity, Newspaper Insert, Club Activities, Mall Activity, Association Activity, Others |
| 5. Digital channels | Checkbox group (5 options) | Required — multi-select: Google, Meta, Webpage, Portal listing, Others |
| 6. Total investment | Radio buttons (5 tiers) | Required — single select: Upto 1 lakhs, 1 to 3 lakhs, 3 to 5 lakhs, 5 to 7 lakhs, 7+ lakhs |
| 7. Inserts Required | Radio (Yes/No) | Required — default: No |
| 8. Standees Required | Radio (Yes/No) | Required — default: No |
| 9. Kiosk Required | Radio (Yes/No) | Required — default: No |
| 10. Tele Callers Required | Radio (Yes/No) | Required — default: No |
| 11. SMS Blast | Radio (Yes/No) | Required — default: No |
| 12. WhatsApp Blast | Radio (Yes/No) | Required — default: No |
| 13. Growth Hub | Radio (Yes/No) | Required — default: No |
| 14. Registration commitment (Count) | Number input with +/- buttons | Required — count of expected registrations |
| Submit | Button | Submits the JBP entry |

## Business Rules
- All 14 fields are mandatory (marked with *)
- Brokerage selection appears to drive the Net Booking commitment field (disabled until brokerage is selected)
- Activities list covers both offline (Expo, Society Activity, Mall Activity, etc.) and online (Digital, Portal Listing) channels
- Digital channels question is conditional on selecting "Digital" in activities (Q4) — needs verification
- Investment tiers are in Indian Lakhs (₹1L = ₹100,000)
- Resource requests (Inserts, Standees, Kiosk, Tele Callers, SMS/WhatsApp Blast, Growth Hub) default to "No"
- Registration commitment is a separate metric from booking commitment

## Data
- Entities: JBP entry linked to a specific cycle
- Input fields: 14 structured questions covering financial commitment, manpower, activities, channels, investment, resources, and targets

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Empty form | All fields at defaults, not saved | ![[screenshots/cp-portal/jbp-add-entry.png]] |
| Full form view | Complete form with all 14 questions visible | ![[screenshots/cp-portal/jbp-add-entry-full.png]] |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| JBP planning | initial_project_overview.md | ✅ Yes |

## Related Screens
- [[JBP Dashboard]] — parent screen, accessed via "Back to Dashboard"
- [[Dashboard]] — booking and registration metrics relate to JBP commitments

## BA Notes
> [!NOTE]
> The JBP form is a rich business planning tool that goes well beyond what the requirements describe as "JBP planning". It captures detailed operational commitments including specific marketing activities, digital channels with budget allocation, physical resource needs, and separate booking vs registration targets.

> [!NOTE] Inferred — not confirmed in requirements
> "Growth Hub" (Q13) appears to be a HOABL-specific program or facility. Its exact nature is not described in requirements.

> [!QUESTION]
> What is the relationship between "Brokerage to be Earned" (Q1) and "Net Booking commitment" (Q2)? The UI suggests booking commitment is auto-calculated from brokerage selection — what is the formula?
