---
title: HOABL / Xanadu Project Summary
tags:
  - hoabl
  - xanadu
  - product
  - real-estate
  - crm
  - customer-portal
  - cp-portal
  - admin-portal
created: 2026-03-10
updated: 2026-03-10
---

# HOABL / Xanadu Project Summary

## Overview

HOABL / Xanadu is being designed as a multi-project real-estate sales, allocation, booking, and post-booking platform for developers.

It is not just a customer portal. It is a full operating system for the developer's sales journey across:
- public project discovery
- channel partner acquisition
- customer registration
- unit allocation
- booking
- KYC
- payment tracking
- home-loan coordination
- support
- analytics

From a product point of view, the platform is intended to support multiple projects in parallel, each with separate rules for inventory, typologies, registration, allocation, payment schedules, and stakeholder access.

---

## Core Product Vision

The product combines multiple systems into one platform:
- a public project discovery layer
- a [[Customer Portal]]
- a [[CP Portal]]
- an [[Admin Portal]]
- internal sales and operations workflows
- a common project-centric data model

In one line:

> HOABL / Xanadu is a configurable, multi-project real-estate booking platform that lets developers manage public project discovery, customer registration, allocation, booking, KYC, loan initiation, payments, CP channel sales, support, and analytics in one system.

---

## Main Personas

## 1. Customer

The customer journey includes:
- discovering projects from public channels
- viewing project details on a public landing page
- creating a profile
- registering interest in a project
- selecting typology and quantity
- paying registration fees where applicable
- waiting for allocation
- selecting or accepting a unit during allocation
- paying booking amount
- completing KYC and profile steps
- starting the home-loan process
- tracking payments and schedule
- downloading documents
- raising support tickets

A key business rule is that registration captures **expression of interest**, not actual unit assignment.

---

## 2. Channel Partner (CP)

The CP is a major acquisition and conversion persona.

The CP journey includes:
- CP registration
- document submission and compliance
- project access
- team and user management
- JBP planning
- lead creation
- registration link and QR-based acquisition
- site-visit booking
- customer registration assistance
- conversion tracking
- commission visibility
- withdrawal requests
- performance analytics by project and agent

This makes the CP a first-class business channel in the platform, not a side feature.

---

## 3. CP Hierarchy

A major product rule is clean CP hierarchy management.

Current direction:
- a Master CP cannot be under another CP
- a Member CP cannot belong to multiple masters
- self-mapping is not allowed
- hierarchy affects visibility, reporting, and ownership

This structure is being kept intentionally simple to avoid messy reporting and payout logic.

---

## 4. Sales / SM / Team Leads

Internal sales personas participate in assisted conversion journeys.

Their involvement includes:
- handling customer interactions
- managing follow-ups
- participating in video-call based journeys
- supporting site visits
- capturing feedback
- helping move customers from interest to booking

There is explicit thinking around swim-lane based flows between admin, customer, and SM from registration to booking.

---

## 5. Admin / Operations

Admin is the most powerful operational persona in the system.

Admin capabilities include:
- project setup and management
- registration rule configuration
- allocation setup
- inventory control
- payment schedule setup
- CP approval and CP view management
- CP hierarchy mapping
- content and message management
- analytics access
- support workflow management
- financial exception handling
- car-park inventory handling
- home-loan discount handling
- offline and manual payment entry

Admin is effectively the control center for how each project runs.

---

## 6. Developer / Tenant

At the business level, the platform is being thought through as tenant-aware and white-label ready.

That means:
- multiple developers or business entities should be supportable
- multiple projects should coexist in the same platform
- each tenant or project may have its own branding, rules, content, and operations
- permissions and reporting should remain isolated by tenant and project

---

## End-to-End Business Journey

The core business flow currently looks like this:

1. Customer discovers a project from public sources such as ads, CP referrals, social media, or landing pages.
2. Customer views project details without needing to log in.
3. Customer registers by creating a profile and selecting typology and quantity.
4. Registration may be free, fixed-price, or per-unit paid depending on project configuration.
5. At this stage, expression of interest is captured, but no specific unit is assigned.
6. Customer waits for allocation to open.
7. During allocation, the customer may either:
   - choose a unit, or
   - be assigned a unit by the developer
8. Customer pays the configured booking amount within the allowed time window.
9. After booking, the customer proceeds into KYC, profile completion, home-loan, milestone payment tracking, document access, and support.

---

## Allocation Engine

Allocation is one of the most important parts of the product.

Different allocation modes have been discussed:
- static allocation
- dynamic allocation
- physical-event style allocation flows
- developer-controlled assignment vs customer choice

This is a core differentiator because allocation changes:
- customer experience
- booking urgency
- operational complexity
- data ownership and history tracking

There has also been discussion around dynamic allocation edge cases, such as what other waiting customers should see when one customer temporarily locks or initiates payment on a unit.

---

## Payments and Financial Operations

The project has a strong payments backbone.

### Payment layers in scope
- registration fee payment
- booking payment
- milestone payment schedule mapping
- milestone payment collection
- offline milestone payment capture
- manual admin entries
- receipts, invoices, and payment visibility

### Payment schedule design direction
A key design thread is the distinction between:
- original schedule
- current schedule
- booking-specific milestone entries

The expected business logic is:
- customer selects an applicable schedule during booking
- booking stores the original schedule
- downstream automation creates a booking or unit-specific current schedule
- milestone records get created against that current schedule
- milestone payment entries are tracked separately

This means the system treats payment schedules as business objects, not just static labels.

---

## Post-Booking Journey

Once a unit is booked, the system continues supporting the customer through:
- KYC and document collection
- allotment and agreement-related steps
- home-loan initiation and tracking
- milestone payment tracking
- document download
- issue logging and support

This is important because the product is not limited to pre-booking acquisition. It continues into post-booking customer servicing.

---

## Assisted Sales, Site Visits, and Feedback

The project includes assisted conversion journeys.

These include:
- site-visit booking
- approval and status tracking for visits
- video-call or assisted call workflows
- feedback submission by both SM and customer after calls

This shows the platform is not only self-serve. It also supports guided conversion journeys.

---

## Customer Support / Ticketing

Customer support is being designed as part of the customer portal.

Key expected capabilities include:
- create new ticket
- choose ticket type based on project context
- raise requests such as car park or loan callback
- provide structured data depending on request type
- view ticket listing

Examples of structured logic discussed:
- for car park requests, system should ask number of car parks required
- for loan callback requests, system should ask preferred date and 2-hour time slot

The support model is operational and workflow-oriented rather than conversation-thread oriented.

---

## CP Portal Scope

The CP Portal is one of the richest parts of the product.

Major functions include:
- CP registration
- organization and team setup
- user invitation and deactivation
- project-wise access
- customer pre-fill and assisted registration
- JBP planning
- lead tracking
- site-visit booking
- campaign links and QR generation
- conversion tracking
- commission visibility
- withdrawal requests
- agent and project performance analytics

This makes the CP Portal a true channel-sales workspace.

---

## Admin Portal Scope

The Admin Portal is designed as a deeply configurable business operations panel.

Major capabilities include:
- project setup
- public page and message control
- registration open/close handling
- inventory and typology setup
- allocation configuration
- payment and booking rule setup
- CP approval and view screens
- hierarchy management
- analytics dashboards
- support operations
- exception handling
- manual financial entries
- business content configuration through Strapi

The Admin Portal acts as the operational nerve center of the platform.

---

## Strapi Usage

Strapi is being used as a business content and configuration layer.

Examples discussed include:
- registration closed message
- registration closed creative
- public-facing content management
- configurable business messaging

This suggests the product is intentionally separating operational content from core application code.

---

## Multi-Tenancy and White-Labeling Direction

A repeated product theme is building the platform in a way that supports multi-tenancy and white-label readiness.

Implications include:
- multiple developers can potentially use the same platform foundation
- each tenant can have its own projects
- project-level business models can vary
- branding can differ across implementations
- permissions, reporting, and content must remain segmented
- public pages and workflows should be configurable without rebuilding the product each time

This is important from a productization point of view because it prevents the platform from becoming a one-off custom solution.

---

## Analytics and Reporting

Analytics is an important cross-cutting module.

Expected reporting areas include:
- customer funnel metrics
- CP funnel metrics
- registrations
- bookings
- JBP completion
- agent performance
- project performance
- conversion tracking
- operational usage metrics

Both Admin and CP personas are expected to benefit from analytics.

---

## Important Business Rules Identified So Far

- Registration captures interest, not actual unit assignment.
- Registration pricing may be free, fixed, or per quantity.
- Allocation can be customer-choice based or developer-assigned.
- Booking is confirmed only after payment within the configured window.
- CP hierarchy is intentionally limited to one clean level.
- Car-park requests are inventory-backed.
- Support journeys are project-contextual.
- Payment schedules may evolve from common schedule IDs to booking-specific schedules.
- Historical visibility and reporting behavior matters when mappings or assignments change.

---

## Overall Product Positioning

The best way to understand this project is:

HOABL / Xanadu is a combination of:
- developer sales platform
- channel partner platform
- customer booking platform
- admin control center
- post-booking operations platform