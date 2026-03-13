---
title: "Minutes of Meeting — BMAD Party Mode Kickoff"
type: decision
date: 2026-03-12
confirmed-by: ishaan (project owner)
participants:
  - ishaan (project owner)
  - Mary (Business Analyst)
  - John (Product Manager)
  - Bob (Scrum Master)
  - Winston (Architect)
  - Sally (UX Designer)
  - Full BMAD agent team (17 agents)
updated: 2026-03-12
---

# Minutes of Meeting — BMAD Party Mode Kickoff

**Date:** 2026-03-12
**Format:** BMAD Party Mode — full team collaborative session
**Called by:** ishaan (project owner)

---

## Agenda

1. Full team onboarding — scan the entire project
2. Establish ground rules for documentation and collaboration
3. Extract all mind dump content into the vault
4. Set up new folder structure for wireframes and stories

---

## Context Provided by ishaan

- All legacy documentation and mind dumps have been captured in the `mind_dump/` folder
- UAT application screenshots have been captured in the `screenshots/` folder
- Initial observations have been documented in the Obsidian vault with help of the ba-analyst agent
- The full BMAD team is being brought in for the first time

---

## Actions Taken

### 1. Full Project Scan

The entire team scanned all project assets in parallel:

- **Raw requirements / Mind dump**: 10 files (2 markdown, 7 .docx, 1 .pdf) covering buyer journey, allocation logic, admin features, offline payments, SM module, cancellation flows
- **Screenshots**: 66 images across 12 module folders from UAT app
- **Existing vault**: 38 of ~68 screens documented, 90+ business rules, 34 open questions, 5 personas
- **Project infrastructure**: CLAUDE.md rules, ba-analyst agent definition, BMAD framework with 59 command stubs

### 2. Ground Rules Established (ishaan approved)

| Rule | Detail |
|------|--------|
| Everything discussed gets documented | All conclusions, decisions, and requirements go to the vault |
| Wireframes folder | `xanadu_obsidian_vault/wireframes/` — organized by module, separate from screenshots |
| Stories folder | `xanadu_obsidian_vault/stories/` — organized by epic, `_backlog.md` as master index |
| Mind dump is staging | Binary files extracted to vault; originals stay as archive |
| Domain language is law | GHNG, Channel Partner, Typology, FAV, EBB — no substitutions |
| Module ownership | No simultaneous writes to same file; append-only for shared files |
| Asset separation | Screenshots = current state, Wireframes = target state, Modules = requirements, Stories = JIRA specs |

Decision logged: [[2026-03-12-vault-structure-ground-rules]]

### 3. Mind Dump Extraction — All 8 Binary Files Ingested

| Source File | Vault Document | Key Content |
|---|---|---|
| `buyer journy.docx` | [[modules/customer-portal/Buyer-Journey-Detailed\|Buyer Journey — Detailed Flow]] | 10-stage customer journey, registration form fields, integration map (Strapi, Kaleyra, LeadSquared, Equifax, Easebuzz) |
| `Allocation Logic - Naigaon - 16th Sep.pdf` | [[modules/allocation-engine/Allocation-Logic-Algorithm\|Allocation Logic — Naigaon Algorithm]] | Band segmentation (4 bands, 35 floors), pre-allocation (3 customers/unit), drop logic, dummy customers, 2-day allocation process, 4-stage refund chain |
| `Admin_Allocation_screen.docx` | [[modules/admin-portal/Allocation-Campaigns-Detailed\|Allocation Campaigns — Detailed Spec]] | Campaign types (Dynamic/Static/Registration-Only), immutability rule, round-wise reporting, Stop Allocation Now, CSV exports |
| `home_loan_car_park_admin_update.docx` | [[modules/admin-portal/Home-Loan-Car-Park-Admin\|Home Loan & Car Park — Admin Controls]] | FAV formula, cost sheet snapshot, payment schedule recalculation, credit carry-forward, unit swap logic |
| `HOABL_Offline_Unit_Assignment.docx` | [[modules/admin-portal/Offline-Unit-Assignment\|Offline Unit Assignment]] | Admin assigns unit + captures offline booking payment, eligibility rules, 9 atomic system actions, LSQ activity creation |
| `HOABL_Cancel Registration.docx` | [[modules/admin-portal/Cancel-Registration\|Cancel Registration]] | Admin cancels GHNG after offline refund, soft delete logic, re-registration with new GHNG |
| `Offline Milestone Payment.docx` | [[modules/admin-portal/Offline-Milestone-Payment\|Offline Milestone Payment — Maker-Checker]] | Principal-only offline, 5-status workflow, customer submit + admin checker + admin maker flows, LSQ BA2 reversal limitation |
| `SM Physical Allocation and VC Module.docx` | [[modules/admin-portal/SM-Physical-Allocation-VC-Module\|SM Physical Allocation & VC Module]] | 3-persona feature set, callback/VC scheduling, 3-step physical allocation (scan QR → select units → proceed to pay with inventory lock), admin event setup |

### 4. New Open Questions Surfaced

**UNANSWERED-QUESTIONS.md** grew from 34 to **48 items**. New questions:

| # | Topic | Source |
|---|-------|--------|
| 35-40 | Allocation algorithm edge cases (timer conflicts, queue cap, Day 2 mechanics, band rationale, cross-typology drops, admin override) | Allocation Logic PDF |
| 41-45 | SM module client inputs (customer-level callback, customer-level QR, lock timing, common pool restriction, Excel format) | SM Physical Allocation doc |
| 46 | Refund approval chain conflict (simple vs 4-stage) | Allocation Logic PDF vs Cancel Registration doc |
| 47 | LSQ BA2 reversal limitation | Offline Milestone Payment doc |
| 48 | Dummy customer behavior definition | Allocation Logic PDF |

---

## Vault Metrics After Session

| Metric | Before | After |
|--------|--------|-------|
| Vault documents | ~42 | 53 |
| Business rules documented | ~90 | ~155+ |
| Open questions tracked | 34 | 48 |
| Mind dump files ingested | 2 (markdown only) | 10 (all files) |
| New folders created | — | `wireframes/`, `stories/`, `decisions/` populated |

---

## Decisions Made

1. **Vault structure approved** — wireframes and stories folders with defined conventions
2. **Mind dump extraction approved** — all binary files to be ingested, originals archived
3. **Ground rules approved** — domain language, module ownership, documentation-first approach

---

## Next Steps (not yet started)

- [ ] Define epics and begin writing stories in `stories/`
- [ ] Work through the 48 open questions with stakeholders
- [ ] Create wireframes for proposed/redesigned screens
- [ ] Deep-dive into specific modules as needed
- [ ] Extract integration documentation (`HOABL_Easiloan_API_Documentation_Final.pdf`)

---

*Minutes recorded by BMAD Party Mode session, 2026-03-12*
