# 🚀 Multi-Browser Testing - Quick Reference

## TL;DR - The Basics

```bash
# Run all tests on all 3 browsers in PARALLEL (fastest)
pytest tests/test_admin_login.py -v -n auto

# OR use the helper script
python run_tests.py parallel
```

---

## Common Commands

### Most Used
| Command | What it does |
|---------|------------|
| `pytest tests/test_admin_login.py -v -n auto` | All browsers, parallel, fast ⚡ |
| `python run_tests.py parallel` | Same as above, easier to remember |
| `python run_tests.py sequential` | All browsers, one at a time (easier debugging) |
| `python run_tests.py chromium` | Only Chromium browser |

### Run Specific Tests
| Command | What it does |
|---------|------------|
| `pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login -v` | One test, all 3 browsers |
| `pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login[firefox] -v` | One test, Firefox only |
| `pytest tests/test_admin_login.py -v -m chromium` | All tests, Chromium only |
| `pytest tests/test_admin_login.py -v -m "chromium or firefox"` | All tests, Chromium + Firefox |
| `pytest tests/test_admin_login.py -v -k valid_login` | Tests matching "valid_login" pattern |

### Debugging
| Command | What it does |
|---------|------------|
| `pytest tests/test_admin_login.py -v` | Sequential (easiest for debugging) |
| `pytest tests/test_admin_login.py -v -s` | Show print statements |
| `pytest tests/test_admin_login.py -v --tb=long` | Full traceback on errors |
| `pytest tests/test_admin_login.py -x` | Stop on first failure |
| `pytest tests/test_admin_login.py --co -q` | List all tests without running |

### Performance
| Command | What it does |
|---------|------------|
| `pytest tests/test_admin_login.py -n auto` | Use all CPU cores |
| `pytest tests/test_admin_login.py -n 4` | Use exactly 4 worker processes |
| `pytest tests/test_admin_login.py -n 1` | Use 1 worker (same as sequential) |
| `pytest tests/test_admin_login.py --durations=10` | Show slowest 10 tests |

---

## Browser Selection

### Run Tests on Specific Browsers
```bash
# Chromium only
python run_tests.py chromium
pytest tests/test_admin_login.py -m chromium

# Firefox only
python run_tests.py firefox
pytest tests/test_admin_login.py -m firefox

# WebKit only
python run_tests.py webkit
pytest tests/test_admin_login.py -m webkit

# Chrome + Firefox
pytest tests/test_admin_login.py -m "chromium or firefox"
```

### Test Output Examples
**Test name format:** `test_name[browser_type]`

```
test_valid_admin_login[chromium] PASSED
test_valid_admin_login[firefox] PASSED
test_valid_admin_login[webkit] PASSED
```

---

## Configuration

### Change Base URL
Edit `config/settings.py`:
```python
BASE_URL = "https://your-app.com"
```

**All tests automatically use this URL - no hardcoding!**

### Change Headless Mode
Edit `config/settings.py`:
```python
HEADLESS = False  # See browser window
```

### Change Timeouts
Edit `config/settings.py`:
```python
DEFAULT_TIMEOUT = 30_000  # milliseconds
```

---

## Understanding Test Names

When you run tests, you'll see names like:
```
test_admin_login_page_loads[chromium]
test_admin_login_page_loads[firefox]
test_admin_login_page_loads[webkit]
```

**Breakdown:**
- `test_admin_login_page_loads` = test method name
- `[chromium]` = browser type (parametrized)
- Same test runs on all 3 browsers automatically

---

## Parallel vs Sequential

### Parallel (Fast ⚡)
```bash
pytest tests/test_admin_login.py -n auto
# 14 tests × 3 browsers = 42 test cases → ~45 seconds
```

**Advantages:**
- 3x faster execution
- Good CI/CD pipeline speed
- Can handle high test volume

**Disadvantages:**
- Harder to debug (multiple things running)
- Uses more resources
- Output might be mixed

### Sequential (Easy 🐢)
```bash
pytest tests/test_admin_login.py -v
# 14 tests × 3 browsers = 42 test cases → 125 seconds
```

**Advantages:**
- Easy to debug
- Clear output in order
- Lower resource usage

**Disadvantages:**
- 3x slower
- Takes longer in CI/CD

**Use sequential when:** Debugging a failing test  
**Use parallel when:** Full regression testing

---

## Quick Debugging

### Something Failed in Parallel?
1. Identify the browser: `test_name[firefox]`
2. Re-run that browser specifically:
   ```bash
   python run_tests.py firefox
   ```
3. Or run just that test:
   ```bash
   pytest tests/test_admin_login.py::TestLogin::test_name[firefox] -v -s
   ```

### Check Test Requirements
```bash
# List all tests without running
pytest tests/test_admin_login.py --collect-only -q

# Will show: test_name[chromium], test_name[firefox], test_name[webkit]
```

### Generate Reports
Reports are **automatically generated** after each run:
```
reports/LoginPageTests_<timestamp>.html  # Visual report
reports/LoginPageTests_<timestamp>.json  # Data report
reports/screenshots/                     # Failure screenshots
```

---

## CI/CD Integration

### GitHub Actions
```yaml
- name: Run tests (parallel, all browsers)
  run: pytest tests/test_admin_login.py -v -n auto
```

### Jenkins
```groovy
stage('Test') {
    steps {
        sh 'pytest tests/test_admin_login.py -v -n auto'
    }
}
```

### GitLab CI
```yaml
test:
  script:
    - pytest tests/test_admin_login.py -v -n auto
```

---

## Markers

Create your own test grouping:
```bash
# Run only smoke tests
pytest -m smoke

# Run critical tests
pytest -m critical

# Run specific browser
pytest -m chromium
pytest -m firefox
pytest -m webkit
```

---

## Common Issues & Solutions

### Issue: "pytest: command not found"
```bash
pip install -r requirements.txt
```

### Issue: "-n not recognized"
```bash
pip install pytest-xdist
```

### Issue: "Playwright not installed"
```bash
pip install playwright
playwright install
```

### Issue: Tests hanging
```bash
# Reduce workers or run sequential
pytest tests/test_admin_login.py -n 2  # Use 2 workers instead
pytest tests/test_admin_login.py -v    # Sequential
```

### Issue: Different results in different browsers
```bash
# Run each browser individually to isolate the issue
python run_tests.py chromium
python run_tests.py firefox
python run_tests.py webkit
```

---

## Performance Tips

✅ **Use `-n auto`** - Best performance  
✅ **Run parallel in CI/CD** - Faster pipelines  
✅ **Run sequential locally** - Easier debugging  
✅ **Use markers** - Fine-grained control  
✅ **Check screenshots** - Visual debugging  
✅ **Review reports** - Understand failures  

---

## One-Liners You'll Use

```bash
# The main one: Fast tests on all browsers
pytest tests/test_admin_login.py -v -n auto

# Debug a specific browser
python run_tests.py firefox

# Debug a specific test
pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login -v

# Generate full report (automatic, but rerun to refresh)
python run_tests.py parallel

# Check what tests exist
pytest tests/test_admin_login.py --collect-only -q
```

---

## Keyboard Shortcuts in pytest

| Key | What it does |
|-----|------------|
| `Ctrl+C` | Stop test execution |
| `q` | Quit (in pytest interactive mode) |

---

## Next Steps

1. ✅ Run: `pytest tests/test_admin_login.py -v -n auto`
2. ✅ Check: `open reports/LoginPageTests_*.html`
3. ✅ Debug: Use `python run_tests.py <browser>` if needed
4. ✅ Integrate: Add to CI/CD pipeline

---

**That's it! You're ready to run multi-browser tests! 🚀**
