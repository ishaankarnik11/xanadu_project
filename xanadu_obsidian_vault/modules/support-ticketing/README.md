---
title: Support / Ticketing
tags:
  - module
  - support
  - ticketing
  - customer-service
created: 2026-03-10
updated: 2026-03-10
---

# Support / Ticketing Module

Customer support is designed as part of the customer portal with operational, workflow-oriented ticket management.

## Observed in Live App
- A floating **support widget** button is present on all screens (bottom-right corner)
- Appears to be a third-party integration (Freshdesk-style chat widget)
- No dedicated support ticket listing screen was found in the main navigation

## Expected Capabilities (from Requirements)
- Create new ticket
- Choose ticket type based on project context
- Raise structured requests:
  - **Car park request**: System asks number of car parks required
  - **Loan callback request**: System asks preferred date and 2-hour time slot
- View ticket listing
- Structured data collection per request type

## Business Rules
- Support model is **operational and workflow-oriented** rather than conversation-thread oriented
- Support journeys are **project-contextual** (ticket types vary by project)
- Car-park requests are backed by actual inventory

## Status
**Partially documented** -- floating widget observed but no dedicated ticketing screens found in the customer portal navigation. The full ticketing system may be:
- Embedded in the floating widget (third-party)
- Available only in the Admin Portal
- Under development

See [[UNANSWERED-QUESTIONS]] for clarification.
