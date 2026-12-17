---
name: portal-testing-skill
description: "Use when: you need to run tests, review failures, fix flaky tests, improve coverage, or validate automation behavior."
---

# Portal Testing Skill

## Objective
Help with test execution, debugging, and reliability improvements for this portal automation project.

## Standard workflow
1. Read the failing test and relevant page or utility code.
2. Identify the root cause before changing code.
3. Keep the fix narrow and based on the actual failure.
4. Re-run the smallest relevant test command to validate the fix.

## Focus Areas

- **Page Object Reliability:** Maintain reusable, scalable, and maintainable page objects.
- **Selector Stability:** Use reliable locators and avoid brittle XPath or dynamic selectors.
- **Wait and Timing Issues:** Handle explicit waits, synchronization, loading indicators, and timeouts.
- **Data-Driven Testing:** Improve parameterization, test data handling, and scenario coverage.
- **Browser/Device Compatibility:** Validate functionality across browsers, resolutions, and devices.
- **Reporting and Logging:** Improve execution reports, screenshots, error logs, and debugging details.
- **Test Framework Architecture:** Improve reusable utilities, fixtures, hooks, and framework structure.
- **Flaky Test Detection:** Identify race conditions, intermittent failures, and synchronization problems.
- **Negative and Edge Case Testing:** Validate invalid inputs, boundary conditions, and unexpected user actions.
- **Regression Testing:** Ensure new changes do not break existing portal functionality.
- **Authentication and Session Management:** Validate login, logout, session expiration, and user permissions.
- **Role-Based Access Testing:** Verify UI elements, menus, buttons, and pages based on user roles.
- **File Upload and Download:** Validate file selection, upload progress, file restrictions, and downloaded content.
- **UI Validation:** Verify text, labels, buttons, dropdowns, tables, notifications, and page elements.
- **Navigation Testing:** Validate menus, breadcrumbs, redirects, browser back/forward, and page transitions.
- **Accessibility Testing:** Validate keyboard navigation, focus handling, and accessible UI elements.
- **Responsive UI Testing:** Validate layouts and interactions across different screen sizes.
- **Test Execution Optimization:** Improve parallel execution, execution time, and test stability.
- **Test Coverage Optimization:** Identify missing scenarios, redundant tests, and untested functionality.
- **Code Quality and Maintainability:** Reduce duplication and improve readability, reusability, and coding standards.
- **Environment Configuration:** Handle QA, staging, environment variables, and configuration differences.

## Validation guidance
- Use the smallest tests that cover the changed behavior.
- If a fix affects shared logic, validate nearby scenarios as well.
- Report any blockers, flaky behavior, or environment issues clearly.
