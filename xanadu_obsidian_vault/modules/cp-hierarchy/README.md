---
title: CP Hierarchy
tags:
  - module
  - cp-hierarchy
  - channel-partner
  - organization
created: 2026-03-10
updated: 2026-03-10
---

# CP Hierarchy Module

Clean CP hierarchy management is a major product rule that affects visibility, reporting, and ownership throughout the platform.

## Hierarchy Rules (from Requirements)
1. A **Master CP** cannot be under another CP
2. A **Member CP** cannot belong to multiple masters
3. **Self-mapping** is not allowed
4. Hierarchy affects visibility, reporting, and ownership

## Design Philosophy
The structure is kept intentionally simple to avoid:
- Messy reporting chains
- Complex payout logic
- Ambiguous ownership

## Impact Areas
- **Visibility**: What data a CP can see depends on hierarchy position
- **Reporting**: Metrics roll up through the hierarchy
- **Ownership**: Lead and customer ownership follows hierarchy rules
- **Payouts**: Commission calculations depend on clean hierarchy

## Status
**Not documented from live app** -- hierarchy management is expected in:
- [[modules/admin-portal/README|Admin Portal]] (hierarchy setup and approval)
- [[modules/cp-portal/README|CP Portal]] (team management view)

See [[UNANSWERED-QUESTIONS]] for clarification.
