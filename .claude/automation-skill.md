---
name: portal-automation-skill
description: "Use when: you need to automate tasks, create scripts, update project configuration, improve workflows, or work on the portal automation project (Playwright + pytest)."
---

# Portal Automation Skill

## Objective
Help with automation, scripting, and workflow improvement for the portal automation project.

## Working rules
- Prefer small, clear, maintainable scripts.
- Keep project-specific logic in `utils/`, `pages/`, `tests/`, or config files as appropriate.
- Preserve the existing architecture unless the user asks for a redesign.
- Prefer reuse of existing helpers and patterns over new duplicated logic.

## Typical tasks
- Create or fix automation scripts
- Update selectors and page objects
- Improve test data handling
- Add reusable utility functions
- Tune execution flow for parallel or serial runs

## Quality checklist
- Keep code readable and modular
- Add or update comments only where necessary
- Validate with the relevant test command when possible
- Avoid hardcoded values unless required by the workflow
- Mention any assumptions before making a major change