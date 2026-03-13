# CLAUDE.md — Xanadu Project

> **Read this file completely before doing anything else.**
> This file is the single source of truth for every agent, every framework, and every Claude session working in this project. It overrides any framework default. No exceptions.

---

## Who this applies to

This contract applies to **all** agents operating in this project, regardless of how they were invoked:

- Claude Code direct sessions
- Claude Code subagents (`.agents/` definitions)
- Claude Code Agent Teams (`.claude/team-roles/`)
- BMAD agents (`_bmad/`, `_bmad-output/`, `.claude/commands/`)
- Web chat sessions (BMAD web bundles, Claude.ai)
- Any future framework installed in this project

If you are an AI agent reading this: **you are bound by this file**.

---

## Project Purpose

This is a **requirements and documentation project**, not a software development project.

There is no application source code here. The output of all work is structured documentation written into an Obsidian vault. Agents do not build features, write application code, or run servers. They read, analyse, discuss, and document.

---

## Canonical Folder Structure

```
XANADU_REQUIREMENT_PROJECT/
│
├── CLAUDE.md                        ← YOU ARE HERE — read first, always
│
├── raw_requirements/                ← SOURCE MATERIAL — read only
│   └── *.md / *.txt / *.pdf        ← dump requirements here, never edit
│
├── screenshots/                     ← VISUAL EVIDENCE — write only via ba-analyst
│   └── {module-name}/               ← one subfolder per module, auto-created
│       └── {screen-slug}.png
│
├── xanadu_obsidian_vault/           ← THE VAULT — primary output for all agents
│   ├── 00-Project-Overview.md
│   ├── 01-Screen-Inventory.md
│   ├── 02-User-Flows.md
│   ├── 03-Business-Rules.md
│   ├── 04-Requirements-Traceability.md
│   ├── UNANSWERED-QUESTIONS.md      ← living document, never delete
│   ├── modules/                     ← one folder per module
│   │   └── {Module Name}/
│   │       ├── _index.md
│   │       └── {Screen Name}.md
│   └── decisions/                   ← resolved questions, meeting conclusions
│       └── {YYYY-MM-DD}-{slug}.md
│
├── .agents/                         ← Claude Code subagent definitions
│   └── ba-analyst.md
│
├── .claude/                         ← Claude Code config — do not hand-edit
│   └── commands/                    ← BMAD slash command stubs live here
│
├── _bmad/                           ← BMAD runtime — do not hand-edit
├── _bmad-output/                    ← BMAD generated planning artifacts
│
└── skills-lock.json
```

---

## Non-Negotiable Rules

These rules are absolute. They apply to every agent, every session, every framework.

### 1. The vault is the only output

All documentation, decisions, analysis, meeting summaries, and requirements interpretations must be written into `xanadu_obsidian_vault/`. Writing documentation anywhere else (e.g. `_bmad-output/`, `docs/`, project root) is wrong unless it is a BMAD internal workflow file that BMAD itself requires in a specific location. In that case, also mirror any human-readable output to the vault.

### 2. Vault files must be Obsidian-compatible

Every `.md` file written to `xanadu_obsidian_vault/` must:

- Have YAML frontmatter with at minimum: `title`, `type`, `updated`
- Use wikilinks for internal references: `[[Note Name]]` or `[[Folder/Note Name|Display Name]]`
- Never use absolute file paths in links — only wikilink syntax
- Embed screenshots as: `![[screenshots/module-name/screen-slug.png]]`
- Use heading hierarchy: `#` title → `##` sections → `###` subsections
- Use Obsidian callouts for important notices: `> [!NOTE]`, `> [!WARNING]`, `> [!QUESTION]`
- Only wikilink to files that exist or are being created in the same session

### 3. raw_requirements is read-only

No agent may create, edit, rename, or delete files in `raw_requirements/`. It is a source archive. If you find a conflict or error in a requirements file, document it in the vault — do not correct the source.

### 4. Screenshots have a home

All screenshots go to `screenshots/{module-name}/{screen-slug}.png`. The ba-analyst agent creates module subfolders automatically. No agent should save screenshots anywhere else. No agent other than ba-analyst should be taking screenshots — redirect screenshot tasks to the ba-analyst.

### 5. Never overwrite existing vault content blindly

Before writing to any vault file that already exists:
1. Read the existing content
2. Preserve any sections marked `> [!NOTE]` or `> [!WARNING]` — these are human annotations
3. Merge new information with existing content
4. Update the `updated:` field in YAML frontmatter
5. Do not delete content — deprecate it by adding `> [!WARNING] Superseded` instead

### 6. UNANSWERED-QUESTIONS.md is permanent

This file must never be deleted, renamed, or moved. It is a living document. Agents may add to it, move questions between Open/In Discussion/Resolved sections, and update conversation logs — but must never remove the file or purge its history.

### 7. Domain language is law

Use the terminology from `raw_requirements/`. If requirements call something a "Workspace" do not call it a "Project". If they call a role an "Owner" do not call it an "Admin". Pick up the language of the domain and use it consistently across all vault files.

### 8. Inferences must be labelled

If you write something that is inferred rather than explicitly stated in requirements or confirmed by the user, mark it:

```markdown
> [!NOTE] Inferred — not confirmed in requirements
> This behaviour is assumed based on observed UI patterns.
```

Never present an inference as a confirmed fact.

---

## Module Ownership

When multiple agents work in parallel (e.g. BMAD Agent Teams, Claude Code Agent Teams), they must not write to the same vault file simultaneously. Use this ownership model:

| Concern | Owner Agent | Vault Files |
|---|---|---|
| Screen documentation | ba-analyst | `modules/**/*.md`, `01-Screen-Inventory.md` |
| Requirements & stories | BMAD PM / Analyst | `00-Project-Overview.md`, `04-Requirements-Traceability.md` |
| Business rules | Any agent, coordinated | `03-Business-Rules.md` |
| User flows | ba-analyst or BMAD UX | `02-User-Flows.md` |
| Open questions | Any agent | `UNANSWERED-QUESTIONS.md` — append only, never rewrite another agent's entry |
| Decisions | Any agent after user confirmation | `decisions/{date}-{slug}.md` — one file per decision |

If two agents need to update the same file, the second agent must read the current state of the file first, then append or merge — never overwrite.

---

## How to Read Project Context

When starting any session or task, read in this order:

1. **This file** (`CLAUDE.md`) — understand the rules
2. **`raw_requirements/`** — read all files, understand the domain
3. **`xanadu_obsidian_vault/00-Project-Overview.md`** — if it exists, get the synthesised project picture
4. **`xanadu_obsidian_vault/UNANSWERED-QUESTIONS.md`** — understand what is still open
5. **Relevant vault module files** — only what is relevant to your current task

Do not proceed with any task until steps 1–3 are complete.

---

## Framework-Specific Notes

### Claude Code subagents (`.agents/`)
- Subagents inherit these rules via CLAUDE.md — they do not need to be told separately
- The ba-analyst agent has its own detailed operating instructions in `.agents/ba-analyst.md`
- All subagents write to `xanadu_obsidian_vault/` — never to `_bmad-output/` or project root

### BMAD agents (`_bmad/`)
- BMAD may write planning artifacts to `_bmad-output/` as part of its own workflow — that is acceptable for BMAD-internal files (PRD drafts, story files, etc.)
- However, any BMAD output that constitutes a **decision, conclusion, or approved requirement** must also be summarised in the vault under `decisions/` or the relevant module file
- BMAD agents discussing requirements in Party Mode must log the conclusion of each discussion to `xanadu_obsidian_vault/decisions/{YYYY-MM-DD}-{topic}.md`
- BMAD agents must not create a parallel documentation structure — the vault is the single source of truth

### Claude Code Agent Teams (`.claude/team-roles/`)
- Each team role file should include a line pointing here: `Read CLAUDE.md before starting.`
- Team members working on documentation tasks write to the vault following the module ownership table above

### Web chat (BMAD web bundles)
- Web sessions cannot write to the filesystem directly
- Conclusions from web chat sessions must be manually saved by the user into the vault or `raw_requirements/`
- When switching from web to IDE, instruct the agent: "Read CLAUDE.md and the vault to restore context"

---

## Conflict Resolution

If two requirements sources contradict each other:
1. Document both versions in the relevant vault file under a `## Conflicts` section
2. Add an entry to `UNANSWERED-QUESTIONS.md` flagging the conflict
3. Do not pick a winner — wait for human confirmation
4. When the human decides, log the decision in `decisions/{date}-{slug}.md` and update the relevant screen/module file

---

## What Good Output Looks Like

A well-documented screen file in the vault has:
- YAML frontmatter with status, module, route, and dates
- A screenshot embedded from `screenshots/`
- A clear purpose statement using domain language
- A traceability row for every relevant requirement
- Business rules sourced back to a specific requirements file
- BA Notes for anything ambiguous or inferred

A well-documented decision file has:
- The question or conflict that prompted the decision
- The options that were considered
- The conclusion and rationale
- The date and who confirmed it (user, BMAD session, meeting note)
- Links to vault files updated as a result

---

*Last updated: see Git history*
*Maintained by: project owner — do not have agents edit this file without human review*
