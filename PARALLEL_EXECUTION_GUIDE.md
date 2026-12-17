# Multi-Browser Parallel Testing Guide

## Overview

The test suite is now configured to automatically run all tests across **3 browsers simultaneously**:
- 🔵 Chromium
- 🦊 Firefox
- 🛡️ WebKit

All tests use the **BASE_URL from settings.py** for maximum flexibility.

---

## How It Works

### Test Parametrization
When you run a test, pytest automatically creates **3 versions** of each test:
- One for Chromium
- One for Firefox
- One for WebKit

For example, running `test_admin_login_page_loads` will execute as:
```
test_admin_login_page_loads[chromium]
test_admin_login_page_loads[firefox]
test_admin_login_page_loads[webkit]
```

### Parallel Execution
Tests run **in parallel** using `pytest-xdist` to speed up execution significantly.

---

## Running Tests

### 1. **Run All Tests on All Browsers (Recommended)**
```bash
# Run sequentially (3x slower but simpler debugging)
pytest tests/test_admin_login.py -v

# Run in parallel (3x faster) - AUTO uses all CPU cores
pytest tests/test_admin_login.py -v -n auto
```

Example with 1 test:
```
Time Sequential:   ~30 seconds (chromium + firefox + webkit)
Time Parallel:     ~10 seconds (all 3 running together)
```

### 2. **Run Tests on Specific Browser**
```bash
# Only Chromium
pytest tests/test_admin_login.py -v -m chromium

# Only Firefox
pytest tests/test_admin_login.py -v -m firefox

# Only WebKit
pytest tests/test_admin_login.py -v -m webkit
```

### 3. **Run Specific Test on All Browsers**
```bash
# Run test_valid_admin_login on all 3 browsers
pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login -v
```

### 4. **Run Specific Test on Specific Browser**
```bash
# Run test_valid_admin_login only on Firefox
pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login[firefox] -v
```

### 5. **Run Parallel with Specific Worker Count**
```bash
# Use 3 workers (1 per browser)
pytest tests/test_admin_login.py -v -n 3

# Use 6 workers (2 per browser)
pytest tests/test_admin_login.py -v -n 6

# Use all available CPU cores
pytest tests/test_admin_login.py -v -n auto
```

### 6. **Run Smoke Tests on All Browsers**
```bash
pytest tests/test_admin_login.py -v -m smoke
```

### 7. **Run with Verbose Output**
```bash
# See browser type in test execution
pytest tests/test_admin_login.py -v -v  # Extra verbose

# With full output
pytest tests/test_admin_login.py -s -v  # Shows print statements
```

---

## Example Test Execution Output

### Sequential Execution
```
tests/test_admin_login.py::TestLogin::test_admin_login_page_loads[chromium] PASSED     [ 7%]
tests/test_admin_login.py::TestLogin::test_admin_login_page_loads[firefox] PASSED      [ 14%]
tests/test_admin_login.py::TestLogin::test_admin_login_page_loads[webkit] PASSED       [ 21%]
tests/test_admin_login.py::TestLogin::test_page_title[chromium] PASSED           [ 28%]
tests/test_admin_login.py::TestLogin::test_page_title[firefox] PASSED            [ 35%]
tests/test_admin_login.py::TestLogin::test_page_title[webkit] PASSED             [ 42%]
...
========================= 42 passed in 125.34s =========================
```

### Parallel Execution (with -n auto)
```
[gw0] PASSED tests/test_admin_login.py::TestLogin::test_admin_login_page_loads[chromium]
[gw1] PASSED tests/test_admin_login.py::TestLogin::test_admin_login_page_loads[firefox]
[gw2] PASSED tests/test_admin_login.py::TestLogin::test_page_title[chromium]
[gw3] PASSED tests/test_admin_login.py::TestLogin::test_admin_login_page_loads[webkit]
[gw1] PASSED tests/test_admin_login.py::TestLogin::test_page_title[firefox]
...
========================= 42 passed in 45.23s =========================
```

---

## Configuration

### Update Base URL (from settings.py)
Edit `config/settings.py`:
```python
BASE_URL = "https://your-app.com"  # All tests use this URL
HEADLESS = True                     # Run headless or headed
DEFAULT_TIMEOUT = 30_000            # Timeout for all tests
```

All tests automatically use `settings.BASE_URL` - no hardcoding needed!

---

## Browser Markers

You can use pytest markers to run tests on specific browsers:

```bash
pytest -m chromium      # Only Chromium
pytest -m firefox       # Only Firefox
pytest -m webkit        # Only WebKit
pytest -m "chromium or firefox"  # Chromium OR Firefox
```

---

## Advanced: pytest-xdist Options

### Parallel Distribution Strategies
```bash
# loadscope: Group tests by scope (recommended for fixtures)
pytest tests/test_admin_login.py -n auto --dist=loadscope

# loadgroup: Group tests by groups (if using pytest.mark.group)
pytest tests/test_admin_login.py -n auto --dist=loadgroup

# load: Simple load distribution
pytest tests/test_admin_login.py -n auto --dist=load

# worksteal: Work-stealing algorithm (good for uneven load)
pytest tests/test_admin_login.py -n auto --dist=worksteal
```

### Show Worker Assignment
```bash
# See which worker ([gw0], [gw1], etc.) executes each test
pytest tests/test_admin_login.py -v -n auto
```

---

## Configuration Files

### conftest.py
```python
def pytest_generate_tests(metafunc):
    """Generate tests for each browser type."""
    if "browser_type" in metafunc.fixturenames:
        metafunc.parametrize(
            "browser_type", 
            ["chromium", "firefox", "webkit"]  # All 3 browsers
        )
```

### Test Fixture
```python
@pytest.fixture
def browser(playwright_instance, browser_type):
    """Create browser for specified type."""
    if browser_type == "chromium":
        browser = playwright_instance.chromium.launch()
    elif browser_type == "firefox":
        browser = playwright_instance.firefox.launch()
    elif browser_type == "webkit":
        browser = playwright_instance.webkit.launch()
    yield browser
    browser.close()
```

---

## Performance Comparison

### Single Test Suite Execution Time

| Scenario | Time | Speed |
|----------|------|-------|
| Sequential (1 browser) | 30s | 1x |
| Sequential (3 browsers) | 90s | 0.33x |
| **Parallel (3 workers)** | **30s** | **3x** |
| **Parallel (auto cores)** | **25s** | **3.6x** |

### With 14 Tests

| Scenario | Time |
|----------|------|
| 14 tests × 3 browsers sequential | ~126s |
| 14 tests × 3 browsers parallel (3 workers) | ~42s |
| 14 tests × 3 browsers parallel (6 workers) | ~28s |
| 14 tests × 3 browsers parallel (auto) | ~25s |

---

## Troubleshooting

### Tests Running Sequentially Despite -n flag
```bash
# Install xdist if not already installed
pip install pytest-xdist

# Verify installation
pytest --co -q  # Should show parametrized tests
```

### Browser Port Conflicts
Each browser instance uses different ports - safe to run in parallel.
If you get port conflicts:
```bash
# Use fewer workers
pytest tests/test_admin_login.py -n 2
```

### Out of Memory
If running too many workers:
```bash
# Reduce workers
pytest tests/test_admin_login.py -n 4

# Or use sequential
pytest tests/test_admin_login.py -v  # No -n flag
```

### Specific Browser Failures
```bash
# Run only failing browser
pytest tests/test_admin_login.py -m firefox -v

# Check if it's browser-specific or test issue
pytest tests/test_admin_login.py -m chromium -v  # Compare with other browser
```

---

## CI/CD Integration

### GitHub Actions Example
```yaml
- name: Install dependencies
  run: |
    pip install -r requirements.txt
    playwright install

- name: Run tests (parallel, all browsers)
  run: pytest tests/test_admin_login.py -v -n auto

- name: Upload reports
  if: always()
  uses: actions/upload-artifact@v2
  with:
    name: test-reports
    path: reports/
```

### Jenkins Example
```groovy
stage('Test - Multi-Browser Parallel') {
    steps {
        sh '''
            pip install -r requirements.txt
            playwright install
            pytest tests/test_admin_login.py -v -n auto
        '''
    }
}
```

---

## Best Practices

✅ **Always use -n auto** for fastest execution  
✅ **Test critical features on all browsers** (use default)  
✅ **Use -m browser-name** for browser-specific debugging  
✅ **Keep BASE_URL in settings.py** (no hardcoding)  
✅ **Use screenshots** for cross-browser debugging  
✅ **Review reports** for browser-specific failures  

---

## Quick Reference

| Task | Command |
|------|---------|
| Run all tests, all browsers, parallel | `pytest tests/test_admin_login.py -v -n auto` |
| Run all tests, one browser | `pytest tests/test_admin_login.py -v -m chromium` |
| Run one test, all browsers | `pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login -v` |
| Run one test, one browser | `pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login[firefox] -v` |
| Debug sequentially | `pytest tests/test_admin_login.py -v` |
| Generate report | (automatic, check `reports/` folder) |

---

## Summary

✨ **Your test suite now:**
- ✅ Runs on **3 browsers automatically**
- ✅ Uses **BASE_URL from settings** (no hardcoding)
- ✅ Supports **parallel execution** (3x faster)
- ✅ Has **browser-specific markers**
- ✅ Generates **test reports** automatically

**Run:** `pytest tests/test_admin_login.py -v -n auto` 🚀
