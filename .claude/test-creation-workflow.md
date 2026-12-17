---
name: portal-test-creation-workflow
description: "Use when: creating a new test scenario or feature in this Playwright + pytest project. Enforces the required order: POM class first, then test data, then test."
---

# Portal Test Creation Workflow

## Objective
Every new feature/test must be built in this exact order so the framework stays clean and the POM stays the single source of truth for selectors.

## Required order — do NOT skip or reorder

### Step 1 — Create / extend the Page Object (POM) class
- Always first. A test should never reference raw selectors.
- Put the page class under `pages/<area>/<page>.py`, extending `BasePage` from `pages/base_page.py`.
- Add **action methods** (e.g. `click_events()`, `search()`) and **assertion helpers** (e.g. `is_events_visible()`), not raw `page.click()` calls.
- Use stable locators only: `get_by_test_id(...)`, `get_by_role(...)`, `get_by_label(...)`, `get_by_text(...)`. Avoid brittle XPath/CSS chains.
- Expose element locators as class attributes so tests read like specs.
- If the page already exists, extend it — do not create a duplicate.

### Step 2 — Create / extend test data
- Only after the POM exposes the needed actions.
- Put data in `test_data/<domain>_data.py` as a `*TestData` class (see `test_data/login_data.py` for the established pattern).
- Include: valid inputs, invalid inputs, edge cases, and expected outcomes/messages.
- Use `Faker` for generated values where appropriate; never hardcode real credentials in committed data.
- If data already covers the scenario, reuse it — do not duplicate.

### Step 3 — Write the test
- Only after the POM and data exist.
- Put tests in `tests/<test_class>.py`.
- Use fixtures from `conftest.py` (`page`, `browser`, `browser_type`, `test_report`, etc.).
- One assertion of intent per test; parametrize across browsers via the existing `browser_type` fixture rather than manual loops.
- Wrap in the project's try/except + `test_report.add_test_result(...)` pattern so HTML/JSON reports capture pass/fail and duration.

## If a step is not possible
- **POM not possible** (e.g. element unreachable): document the blocker in the test docstring, take a screenshot into `reports/screenshots/`, and fail loudly — do not inline raw selectors in the test.
- **Test data not possible** (e.g. no realistic input): inline a clearly-named local constant in the test, and note it so it can be promoted to `test_data/` later.
- **Test not possible** (e.g. environment down): mark the test `@pytest.mark.skip(reason=...)` with an explicit reason.

## Quality checklist before considering a test complete
- [ ] POM class exists and exposes the action/assertion used by the test
- [ ] Test data lives in `test_data/` (or is explicitly noted as a temporary inline constant)
- [ ] Test uses project fixtures, not ad-hoc browser setup
- [ ] Locators are semantic and stable
- [ ] Assertions check deterministic state, not timing
- [ ] Test is isolated (no shared state, no dependency on other tests)
- [ ] Failure produces actionable evidence (screenshot/trace/report entry)