---
title: "Vault Structure & Ground Rules for Team Collaboration"
type: decision
decided: 2026-03-12
confirmed-by: ishaan (project owner)
---

# Vault Structure & Ground Rules

## Context

With the full BMAD agent team brought in, the team needed ground rules for how all discussions, wireframes, and JIRA stories would be structured and documented going forward. All 17 agents scanned the full project — mind dump, screenshots, and existing vault — and proposed a structure that ishaan approved.

## Decision

### 1. Everything discussed gets documented

Every team discussion that produces a conclusion, decision, or new requirement is written to the vault. No exceptions.

- Decisions → `decisions/`
- Requirements → `modules/{module}/`
- Open questions → [[UNANSWERED-QUESTIONS]]

### 2. New folder: `wireframes/`

Location: `xanadu_obsidian_vault/wireframes/`

- Organized by module, then by screen
- Each wireframe file has frontmatter: `title`, `type: wireframe`, `module`, `status`, `updated`
- Wireframe images embedded with `![[wireframes/module/image.png]]`
- Wikilinked from the corresponding screen doc in `modules/`
- **Wireframes are NOT screenshots** — they represent proposed/target state

### 3. New folder: `stories/`

Location: `xanadu_obsidian_vault/stories/`

- Organized by epic: `stories/{EPIC-ID}/{STORY-ID}.md`
- `_backlog.md` is the master index
- Story IDs follow: `{EPIC-ID}-{NNN}` (e.g., `REG-001`, `ALLOC-003`)
- Every story has: User Story, Acceptance Criteria, Business Rules (wikilinked), UI References, Dependencies, Open Questions
- No story reaches `ready` status until all linked questions in [[UNANSWERED-QUESTIONS]] are resolved

### 4. Mind dump is a staging area

- Binary files (.docx, .pdf) get extracted into structured vault documents
- Originals stay in `mind_dump/` as archive
- The vault is the source of truth, not the mind dump

### 5. Domain language is law (reinforced)

- GHNG, not "registration ID"
- Channel Partner, not "agent" or "affiliate"
- Typology, not "unit type"
- FAV, not "final price"
- EBB, not "early discount"

### 6. Module ownership stays in effect

- No two agents write to the same file simultaneously
- Append-only for shared files like [[UNANSWERED-QUESTIONS]]
- Read before write, always

### 7. Asset separation

| Asset | Folder | Purpose |
|-------|--------|---------|
| UAT screenshots | `screenshots/` | Evidence of current state |
| Wireframes | `vault/wireframes/` | Proposed/target state |
| Screen docs | `vault/modules/` | Requirements documentation |
| Stories | `vault/stories/` | JIRA-ready implementation specs |
| Decisions | `vault/decisions/` | Resolved questions & meeting conclusions |

## Files Created

- `xanadu_obsidian_vault/wireframes/_index.md`
- `xanadu_obsidian_vault/stories/_backlog.md`
- Updated `xanadu_obsidian_vault/INDEX.md` with wireframes and stories sections
