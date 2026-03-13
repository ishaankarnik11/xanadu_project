---
title: Allocation Engine
tags:
  - module
  - allocation
  - unit-selection
created: 2026-03-10
updated: 2026-03-12
---

# Allocation Engine

The allocation engine manages how units are assigned to registered customers. It supports visual inventory selection and real-time availability tracking.

## Related Screens
- [[modules/customer-portal/allotment|Allotment]] -- customer-facing allocation interface
- [[modules/allocation-engine/unit-selection|Unit Selection Grid]] -- inventory picker
- [[modules/allocation-engine/Allocation-Logic-Algorithm|Allocation Logic — Naigaon Algorithm]] -- full allocation algorithm with drop logic, band segmentation, tower sequencing, and refund pipeline

## Allocation Modes (from Requirements)
- Static allocation
- Dynamic allocation
- Physical-event style allocation flows
- Developer-controlled assignment vs customer choice

## Key Business Rules
- Allocation opens after registration period closes
- Confirmation window has a hard deadline (countdown timer visible to customer)
- When one customer temporarily locks a unit, other waiting customers should see updated status
- Color-coded statuses: Selected, Available, Sold, Paying Now, Refuge
