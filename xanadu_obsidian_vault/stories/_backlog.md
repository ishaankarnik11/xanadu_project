---
title: Story Backlog
type: index
updated: 2026-03-12
---

# Story Backlog

Master index of all JIRA-ready stories for the Xanadu platform, organized by epic.

> [!NOTE]
> No story moves to `ready` status until all linked questions in [[UNANSWERED-QUESTIONS]] are resolved. Every story must have full acceptance criteria, business rules references, and UI references before it is considered implementation-ready.

## Epics

| Epic ID | Epic Name | Module | Stories | Ready | In Sprint | Done |
|---------|-----------|--------|---------|-------|-----------|------|
| — | — | — | 0 | 0 | 0 | 0 |

## Story Status Legend

| Status | Meaning |
|--------|---------|
| `draft` | Story created, details incomplete or has open questions |
| `ready` | Fully specified, all questions resolved, ready for sprint |
| `in-sprint` | Picked up in active sprint |
| `done` | Implemented and verified |
| `blocked` | Blocked by unresolved question or dependency |

## Story Template

Every story file in this folder follows this structure:

```yaml
---
title: "Story title"
type: story
epic: "EPIC-ID"
story-id: "STORY-ID"
status: draft
priority: must | should | could
module: "module-name"
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```

### Sections required:
1. **User Story** — As a [persona], I want [action], so that [outcome]
2. **Acceptance Criteria** — Numbered, testable criteria
3. **Business Rules** — Wikilinks to [[BUSINESS-RULES]] with rule IDs
4. **UI Reference** — Wikilinks to wireframes and/or screenshots
5. **Dependencies** — Other stories or decisions this depends on
6. **Open Questions** — Wikilinks to [[UNANSWERED-QUESTIONS]] items (must be empty for `ready` status)

## Conventions

- One `.md` file per story, filed under its epic folder: `stories/{EPIC-ID}/{STORY-ID}.md`
- Story IDs follow pattern: `{EPIC-ID}-{NNN}` (e.g., `REG-001`, `ALLOC-003`)
- Epic folders created as epics are defined
- This index is updated every time a story is created or its status changes
