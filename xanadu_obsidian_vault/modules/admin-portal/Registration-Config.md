---
title: Registration Open/Close Configuration
type: screen
module: Admin Portal
route: /admin/registration-config
status: superseded
created: 2026-03-12
updated: 2026-03-12
---

# Registration Open/Close Configuration

> [!WARNING] Superseded
> Registration configuration is handled through the **Configurations** page at `/admin/cms`. Specifically, the "Registration Status" section (bulk upload), "Customer Actions Card" section (typology toggles and quantities), and "Bulk Registration Cancellation" section. See [[modules/admin-portal/Config|Configurations]].

## Route
`/admin/registration-config` (expected — actual is part of `/admin/cms` Config page)

## Screenshot
> [!WARNING]
> No screenshot available — Admin Portal screens beyond login have not been accessed in the live application.

## Purpose
This screen allows admin users to configure registration rules for each project, including whether registration is open, closed, or in a waitlist state, the pricing model for registration fees, and any associated business rules. Registration is a critical step in the customer journey — it captures the customer's expression of interest before allocation.

## Requirements Reference
From `initial_project_overview.md`:
- "registration rule configuration" -- listed as admin capability
- "registration open/close handling" -- listed as admin capability
- "Registration may be free, fixed-price, or per-unit paid depending on project configuration"
- "Registration captures expression of interest, not actual unit assignment"
- "At this stage, expression of interest is captured, but no specific unit is assigned"

## Functional Description
1. Admin navigates to Registration Configuration from the sidebar
2. Admin selects a project to configure
3. Admin sets registration status: Open / Closed / Waitlist
4. Admin configures registration pricing model:
   - Free registration
   - Fixed-price registration (e.g., Rs 999 flat fee)
   - Per-unit/per-quantity pricing
5. Admin configures registration rules:
   - Typology selection requirements
   - Quantity limits per customer
   - Registration period (start/end dates)
6. Admin saves configuration
7. Changes immediately affect the customer-facing registration flow

## UI Elements

| Element | Type | Behaviour / Validation |
|---------|------|------------------------|
| Project selector | Dropdown | Choose which project's registration to configure |
| Registration status | Toggle/Radio | Open / Closed / Waitlist |
| Pricing model | Radio/Dropdown | Free / Fixed Price / Per Quantity |
| Registration fee | Number Input | Fee amount (conditional on pricing model); e.g., Rs 999 |
| Registration period start | Date Picker | When registration opens |
| Registration period end | Date Picker | When registration closes |
| Typology selection | Checkbox/Toggle | Whether customers must select typology during registration |
| Quantity limit | Number Input | Maximum units a customer can register interest for |
| Closed message | Text Input | Custom message displayed when registration is closed |
| Waitlist message | Text Input | Custom message displayed in waitlist mode |
| Save | Button | Saves configuration changes |

> [!NOTE] Inferred -- not confirmed in requirements
> The specific configuration options are inferred from observed customer portal behaviour and requirements text. The actual form may have additional or fewer fields.

## Business Rules
- Registration pricing can be one of three models: free, fixed, or per-quantity -- this is project-configurable
- Registration status (open/closed/waitlist) directly controls what customers see on the registration page
- When registration is closed, a configurable message and creative is shown (observed: "6X RESPONSE! Registrations Are Now Closed. Waitlist Open")
- Registration captures expression of interest only -- no unit assignment happens at this stage
- The observed registration fee is Rs 999 per sub-registration (see [[UNANSWERED-QUESTIONS]] Q-9)
- Changes to registration configuration should take effect immediately for the customer-facing portal

## States

| State | Description | Screenshot |
|-------|-------------|------------|
| Configuration View | Current registration settings for selected project | Not yet captured |
| Edit Mode | Editing registration configuration | Not yet captured |

## Requirements Traceability

| Requirement | Source | Implemented? |
|-------------|--------|--------------|
| Registration rule configuration | initial_project_overview.md | ❓ Not verified |
| Registration open/close handling | initial_project_overview.md | ❓ Not verified |
| Registration pricing: free, fixed, or per quantity | initial_project_overview.md | ❓ Not verified |
| Registration captures interest, not unit assignment | initial_project_overview.md | ❓ Not verified |

## Related Screens
- [[modules/admin-portal/Project-Setup|Project Setup]] -- project-level configuration parent
- [[modules/admin-portal/Public-Page-Content|Public Page Content]] -- registration closed message/creative
- [[modules/customer-portal/Registration|Customer Registration]] -- customer-facing registration screen affected by this configuration
- [[modules/admin-portal/Typology-Setup|Typology Setup]] -- typologies available during registration

## BA Notes
> [!WARNING]
> This screen has NOT been verified in the live application. Documentation is based on requirements from initial_project_overview.md.

> [!QUESTION]
> The requirements state registration pricing may be "free, fixed, or per quantity." The observed fee is Rs 999 per sub-registration. Which model is the current UAT project using? Is it fixed or per-quantity? See [[UNANSWERED-QUESTIONS]] Q-9.
