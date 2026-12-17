# 🏗️ Multi-Browser Architecture Diagram

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    TEST EXECUTION FLOW                          │
└─────────────────────────────────────────────────────────────────┘

                          Start Tests
                              │
                              ▼
                    ┌─────────────────────┐
                    │  conftest.py        │
                    │ pytest_generate_    │
                    │ tests() hook        │
                    └────────────┬────────┘
                                 │
                    ┌────────────┴──────────────┐
                    │ Parametrization: Create  │
                    │ 3 test versions per test │
                    │  ├─ [chromium]           │
                    │  ├─ [firefox]            │
                    │  └─ [webkit]             │
                    └────────────┬──────────────┘
                                 │
              ┌──────────────────┼──────────────────┐
              │                  │                  │
              ▼                  ▼                  ▼
    ┌──────────────────┐┌──────────────────┐┌──────────────────┐
    │ Chromium Version │ Firefox Version   │ WebKit Version   │
    └────────┬─────────┘└────────┬─────────┘└────────┬─────────┘
             │                   │                   │
             ▼                   ▼                   ▼
    ┌──────────────────┐┌──────────────────┐┌──────────────────┐
    │  Browser Fixture │  Browser Fixture  │  Browser Fixture │
    │  Scope: Function │  Scope: Function  │  Scope: Function │
    │  Type: Chromium  │  Type: Firefox    │  Type: WebKit    │
    └────────┬─────────┘└────────┬─────────┘└────────┬─────────┘
             │                   │                   │
             ▼                   ▼                   ▼
    ┌──────────────────┐┌──────────────────┐┌──────────────────┐
    │ Context Fixture  │ Context Fixture   │ Context Fixture  │
    │ (new context)    │ (new context)     │ (new context)    │
    └────────┬─────────┘└────────┬─────────┘└────────┬─────────┘
             │                   │                   │
             ▼                   ▼                   ▼
    ┌──────────────────┐┌──────────────────┐┌──────────────────┐
    │  Page Fixture    │  Page Fixture     │  Page Fixture    │
    │  (new page)      │  (new page)       │  (new page)      │
    └────────┬─────────┘└────────┬─────────┘└────────┬─────────┘
             │                   │                   │
             ▼                   ▼                   ▼
    ┌──────────────────┐┌──────────────────┐┌──────────────────┐
    │  LoginPage Inst. │  LoginPage Inst.  │  LoginPage Inst. │
    │  (POM wrapper)   │  (POM wrapper)    │  (POM wrapper)   │
    └────────┬─────────┘└────────┬─────────┘└────────┬─────────┘
             │                   │                   │
             ▼                   ▼                   ▼
    ┌──────────────────┐┌──────────────────┐┌──────────────────┐
    │ navigate_to_login│ navigate_to_login │ navigate_to_login│
    │ (settings.URL)   │ (settings.URL)    │ (settings.URL)   │
    └────────┬─────────┘└────────┬─────────┘└────────┬─────────┘
             │                   │                   │
             ▼                   ▼                   ▼
    ┌──────────────────┐┌──────────────────┐┌──────────────────┐
    │  TEST EXECUTION  │  TEST EXECUTION   │  TEST EXECUTION  │
    │  [chromium]      │  [firefox]        │  [webkit]        │
    └──────────────────┘└───────────────────┘└──────────────────┘
             │                   │                   │
             └───────────────────┼───────────────────┘
                                 │
                    ┌────────────┴──────────────┐
                    │ Tests Complete - Running  │
                    │ in Parallel (if -n auto)  │
                    └────────────┬──────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────────┐
                    │  test_report fixture        │
                    │  (session-scoped)           │
                    │  Generates:                 │
                    │  ├─ HTML Report             │
                    │  ├─ JSON Report             │
                    │  └─ Screenshots             │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                            All Tests Complete
```

---

## Fixture Hierarchy

```
session scope (created once per test session)
├── playwright_instance ◄─ Used by all tests
│   └── lives until tests complete
│
├── test_report ◄─ Single report for entire session
│   └── generates HTML/JSON at end
│
└── browser_type (parametrized) ◄─ Not a fixture, but used by pytest_generate_tests()
    ├─ "chromium"
    ├─ "firefox"
    └─ "webkit"


function scope (created/destroyed per test)
├─ browser ◄─ Different instance per test parameter
│   └─ Created with browser_type, closed after test
│
├─ context ◄─ New context per test
│   └─ Closed after test
│
├─ page ◄─ New page per test
│   └─ Closed after test
│
├─ login_page ◄─ POM wrapper for page
│   └─ Discarded after test
│
└─ navigate_to_login(autouse=True) ◄─ Auto-runs before all tests
    └─ Uses settings.BASE_URL
```

---

## Parametrization Flow

```
Single test method: test_valid_admin_login()

BEFORE Parametrization:
├─ test_valid_admin_login()  [1 version, 1 browser]


AFTER pytest_generate_tests() in conftest.py:
├─ test_valid_admin_login[chromium]  [v1/v3]
├─ test_valid_admin_login[firefox]   [v2/v3]
└─ test_valid_admin_login[webkit]    [v3/v3]


Each version:
├─ Uses separate browser instance
├─ Uses separate page/context
├─ Runs independently
└─ Contributes to single report
```

---

## Settings.py Integration

```
settings.py (Single Source of Truth)
    │
    ├─ BASE_URL = "https://qa.example.com"
    │   └─ Used by: navigate_to_login()
    │      Every test automatically uses this URL
    │      No hardcoding anywhere!
    │
    ├─ HEADLESS = True
    │   └─ Used by: browser fixture
    │      Controls: headed/headless mode
    │
    ├─ DEFAULT_TIMEOUT = 30_000
    │   └─ Used by: BasePage class
    │      Default wait time for elements
    │
    └─ [Other settings used throughout]
```

---

## Parallel Execution

```
WITHOUT -n flag (Sequential):
Time ────────────────────────────────────────────────────────────►
│ Chromium Test 1    │ Firefox Test 1     │ WebKit Test 1      │
│ Chromium Test 2    │ Firefox Test 2     │ WebKit Test 2      │
│ Chromium Test 3    │ Firefox Test 3     │ WebKit Test 3      │
└────────────────────────────────────────────────────────────────┘
Total Time: ~125 seconds (14 tests × 3 browsers)


WITH -n auto flag (Parallel - RECOMMENDED):
Time ────────────────────────────────────────────────────────────►
│ Chromium T1 │ Firefox T1 │ WebKit T1  │ Chromium T2 │ Firefox T2 │ ...
│ Parallel Execution - Multiple Tests Running Simultaneously    │
└────────────────────────────────────────────────────────────────┘
Total Time: ~42 seconds (3x FASTER! Uses CPU cores efficiently)
```

---

## Report Generation Flow

```
During Test Execution:
├─ Each test runs (chromium, firefox, webkit versions)
├─ test_report fixture accumulates results
│   ├─ test_name
│   ├─ status (PASSED/FAILED)
│   ├─ duration
│   ├─ error_message (if failed)
│   └─ screenshot_path (if failed)
│
└─ After ALL tests complete:
    ├─ test_report.generate_html_report()
    │   └─ Creates: reports/LoginPageTests_TIMESTAMP.html
    │       ├─ Summary statistics
    │       ├─ Test results table
    │       ├─ Browser information
    │       └─ Links to screenshots
    │
    └─ test_report.generate_json_report()
        └─ Creates: reports/LoginPageTests_TIMESTAMP.json
            ├─ Machine-readable format
            ├─ CI/CD pipeline integration
            └─ Test metrics
```

---

## Browser Selection & Markers

```
All Tests (default):
├─ test_[chromium]
├─ test_[firefox]
└─ test_[webkit]
Total: 3 versions per test


pytest -m chromium:
├─ test_[chromium]
└─ (firefox and webkit filtered out)
Total: 1 version per test


pytest -m "chromium or firefox":
├─ test_[chromium]
├─ test_[firefox]
└─ (webkit filtered out)
Total: 2 versions per test


pytest -m webkit:
├─ test_[webkit]
└─ (chromium and firefox filtered out)
Total: 1 version per test
```

---

## File Dependencies

```
conftest.py (Master Config)
    ├─ Imports: settings (BASE_URL, HEADLESS)
    ├─ Imports: LoginPage (POM wrapper)
    ├─ Imports: TestReport (Report generator)
    └─ Provides all fixtures for test_admin_login.py

test_admin_login.py (Pure Tests)
    ├─ Uses: login_page fixture
    ├─ Uses: page fixture
    ├─ Uses: test_report fixture
    ├─ Uses: browser_type parameter
    └─ Contains ONLY test logic

config/settings.py (Configuration)
    ├─ BASE_URL ← Used by navigation
    ├─ HEADLESS ← Used by browser fixture
    └─ All settings centralized

pages/admin/login_page.py (POM)
    ├─ Extends: BasePage
    └─ Uses: settings.DEFAULT_TIMEOUT

utils/report_generator.py (Reporting)
    ├─ Generates: HTML reports
    └─ Generates: JSON reports
```

---

## Execution Modes

```
Mode: PARALLEL (Recommended)
Command: pytest tests/test_admin_login.py -v -n auto
├─ 3 browser versions per test
├─ Multiple tests run simultaneously
├─ Uses all CPU cores
├─ Speed: 3x faster
└─ Output: [gw0], [gw1], [gw2] worker notation

Mode: SEQUENTIAL (Debugging)
Command: pytest tests/test_admin_login.py -v
├─ 3 browser versions per test
├─ One test at a time
├─ Easy to read output
├─ Speed: Slowest but clearest
└─ Output: Ordered, one by one

Mode: SINGLE BROWSER (Debugging)
Command: python run_tests.py chromium
├─ Only chromium versions
├─ Fast feedback
├─ Perfect for debugging
└─ Output: Clean, browser-specific

Mode: HELPER SCRIPT
Command: python run_tests.py parallel
├─ Wraps pytest -n auto
├─ Easy to remember
├─ Shows helpful info
└─ Best for CI/CD
```

---

## Data Flow: URL Resolution

```
BEFORE (Hardcoded):
test_admin_login.py
└─ navigate_to_login("https://qa.example.com/login")
   └─ PROBLEM: URL hardcoded everywhere ❌

AFTER (Settings-Based):
conftest.py (initialize)
├─ Imports: settings.BASE_URL
├─ Login fixture: navigate_to_login()
│   └─ login_page.navigate_to_login(settings.BASE_URL)
│
test_admin_login.py
└─ @pytest.fixture(autouse=True)
   └─ Automatically called before each test
      └─ Points to settings.BASE_URL (no hardcoding) ✅
```

---

## Browser Instance Lifecycle

```
Test Method: test_valid_admin_login[chromium]()

Execution Timeline:
├─ pytest_generate_tests() ← Add [chromium] parametrization
│
├─ @pytest.fixture def browser(playwright_instance, "chromium")
│  └─ browser = playwright_instance.chromium.launch()
│     └─ CREATED: Chromium browser instance
│
├─ @pytest.fixture def context(browser)
│  └─ ctx = browser.new_context()
│     └─ CREATED: New context for this test
│
├─ @pytest.fixture def page(context)
│  └─ page_obj = context.new_page()
│     └─ CREATED: New page for this test
│
├─ @pytest.fixture def login_page(page)
│  └─ LoginPage(page)
│     └─ CREATED: POM wrapper
│
├─ @pytest.fixture(autouse=True) def navigate_to_login(login_page)
│  └─ login_page.navigate_to_login(settings.BASE_URL)
│     └─ NAVIGATES: To login page
│
├─ **TEST METHOD EXECUTES**
│
└─ CLEANUP (automatic):
   ├─ page_obj.close() ← Closures happen automatically
   ├─ ctx.close()
   └─ browser.close()
```

---

## Summary Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    TEST PYRAMID                             │
└─────────────────────────────────────────────────────────────┘
                             ▲
                            ╱│╲
                          ╱  │  ╲
                        ╱    │    ╲
                      ╱  REPORTS   ╲
                    ╱   (HTML/JSON) ╲
                  ╱      ▲
                ╱      ╱ │ ╲      ╲
              ╱      ╱   │   ╲      ╲
            ╱      ╱  FIXTURES  ╲      ╲
          ╱      ╱       ▲       ╲      ╲
        ╱      ╱      ╱││╲╲        ╲      ╲
      ╱  TESTS (14)  Chrom Ff WK  Conftest ╲
    ╱      ▲      Chrom Ff WK       ▲       ╲
  ╱  (42 total:    ▼ ▼ ▼           ▼        ╲
╱    14×3 browsers)                          ╲
                      URL: settings.BASE_URL
                      Browsers: All 3
                      Execution: Parallel
                      Reports: Auto-generated
```

---

**This architecture ensures:**
- ✅ Clean separation of concerns
- ✅ Multi-browser testing built-in
- ✅ Settings-based configuration  
- ✅ Parallel execution capability
- ✅ Professional reporting
- ✅ Easy to maintain and extend
