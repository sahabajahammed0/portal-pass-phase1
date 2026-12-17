---
name: portal-debugging-skill
description: "Use when: the project is failing, behaving inconsistently, or needs root-cause analysis for scripts, tests, or runtime issues."
---

# Portal Debugging Skill

## Objective
Diagnose and fix issues in a structured, evidence-based way.

## Debugging principles
- Start with the actual error and the failing step.
- Check the exact page, selector, element state, or utility involved.
- Verify assumptions before refactoring.
- Make one focused fix at a time.

## Common problem areas
- Missing or stale selectors
- Timing and wait issues
- Browser/session state leakage
- Incorrect credentials or environment values
- Broken file or config references
- Test data mismatch

## Output expectation
When debugging, explain:
- the likely root cause
- the exact file or component involved
- the fix applied
- the validation performed
- any remaining risks or follow-up items
