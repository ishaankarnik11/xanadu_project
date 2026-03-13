# BA Analyst — Invocation Prompt

Copy this prompt into Claude Code to run the ba-analyst agent.
Fill in the variables in [brackets] before running.

---

Use the ba-analyst subagent to fully document my application.

## Project Details
- Project root: XANADU_REQUIREMENT_PROJECT/
- Application URL: [e.g. http://localhost:3000]
- Raw requirements folder: XANADU_REQUIREMENT_PROJECT/raw_requirements/
- Screenshots folder: XANADU_REQUIREMENT_PROJECT/screenshots/
- Vault folder: XANADU_REQUIREMENT_PROJECT/xanadu_obsidian_vault/

## App Access
- Login URL: [e.g. http://localhost:3000/login  — or same as base URL]
- Credentials: [e.g. admin@test.com / password123]
- [Optional] Also document the [role] view using [credentials]

## Special Instructions (optional)
- [e.g. "The onboarding flow is discussed heavily in initial_project_overview.md"]
- [e.g. "Pay extra attention to the billing screens"]
- [e.g. "There is a /admin section that requires a separate login"]

## Your Instructions
1. Read everything in raw_requirements/ before opening any browser
2. Also read all existing files in xanadu_obsidian_vault/ — do not overwrite existing notes
3. Build a complete screen checklist from requirements + app routes
4. Visit every screen in the running app, screenshot every state
5. Save screenshots to screenshots/{module-name}/{screen-slug}.png
6. Write all documentation into xanadu_obsidian_vault/ following Obsidian conventions
7. Create one subfolder under modules/ per module
8. For any screen not referenced in requirements AND not in the vault,
   add it to UNANSWERED-QUESTIONS.md — do not guess its purpose
9. When finished, print the completion summary


---
# Answering Open Questions (run this when you have answers)

I have answers to some open questions in UNANSWERED-QUESTIONS.md.

Use the ba-analyst subagent to process my answers:

Q-[NNN]: [Your answer here]
Q-[NNN]: [Your answer here]

For each answered question:
1. Document my response under the correct module in the vault
2. Update 01-Screen-Inventory.md and 04-Requirements-Traceability.md
3. Mark the question as ✅ Answered in UNANSWERED-QUESTIONS.md
4. Update the relevant module _index.md
