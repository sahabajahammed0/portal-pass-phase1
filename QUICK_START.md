# ⚡ Quick Start Guide

Get up and running with the Login Page Test Suite in 5 minutes!

## Step 1: Install Dependencies (1 minute)

```bash
cd "/home/wadmin/Desktop/ALL automation /portal_pass_phase1"
pip install -r requirements.txt
playwright install chromium
```

## Step 2: Configure Your Application (2 minutes)

### Update Base URL
Edit `config/settings.py`:
```python
BASE_URL = "https://your-app.com"  # Update this
```

### Update Login Credentials
Edit `test_data/login_data.py`:
```python
VALID_USER = {
    "username": "your_email@example.com",  # UPDATE
    "password": "your_password",            # UPDATE
    "description": "Valid credentials for successful login"
}
```

### Update UI Locators (if needed)
Inspect your login page and update locators in `pages/admin/login_page.py`:
```python
USERNAME_INPUT = "//input[@id='username']"    # Inspect and update
PASSWORD_INPUT = "//input[@id='password']"    # Inspect and update
LOGIN_BUTTON = "//button[@type='submit']"     # Inspect and update
```

## Step 3: Run Tests (1 minute)

```bash
# Run all login tests
pytest tests/test_admin_login.py -v

# Run a specific test
pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login -v

# Run and stop on first failure
pytest tests/test_admin_login.py -x
```

## Step 4: View Reports (1 minute)

After tests complete, check the generated reports:
```bash
# HTML Report
open reports/LoginPageTests_*.html

# JSON Report
cat reports/LoginPageTests_*.json
```

---

## Common Commands

| Command | Description |
|---------|-------------|
| `pytest tests/test_admin_login.py -v` | Run all tests with verbose output |
| `pytest tests/test_admin_login.py -s` | Run tests with print statements visible |
| `pytest tests/test_admin_login.py -k valid` | Run tests matching "valid" in name |
| `pytest tests/test_admin_login.py --collect-only` | List all tests without running |
| `pytest tests/test_admin_login.py -m smoke` | Run only smoke tests |
| `pytest tests/test_admin_login.py --tb=short` | Show short traceback format |

---

## Understanding the Test Output

### Example Test Run
```
tests/test_admin_login.py::TestLogin::test_admin_login_page_loads PASSED        [ 10%]
tests/test_admin_login.py::TestLogin::test_page_title PASSED              [ 20%]
tests/test_admin_login.py::TestLogin::test_valid_admin_login PASSED             [ 30%]
tests/test_admin_login.py::TestLogin::test_remember_me PASSED  [ 40%]
tests/test_admin_login.py::TestLogin::test_invalid_password PASSED        [ 50%]
tests/test_admin_login.py::TestLogin::test_invalid_username PASSED        [ 60%]
tests/test_admin_login.py::TestLogin::test_empty_username PASSED          [ 70%]
tests/test_admin_login.py::TestLogin::test_empty_password PASSED          [ 80%]
tests/test_admin_login.py::TestLogin::test_empty_credentials PASSED       [ 90%]

========================= test session starts =========================
✓ 9 passed in 45.23s
```

### Report Location
```
✓ Report generated: reports/LoginPageTests_20231015_143022.html
✓ JSON Report generated: reports/LoginPageTests_20231015_143022.json
```

---

## Test Categories

### 🟢 UI Tests (Fast - ~5s)
- Page loads with all elements
- Correct page title

### 🟡 Functional Tests (Medium - ~15s)
- Valid login
- Login with Remember Me

### 🔴 Negative Tests (Medium - ~20s)
- Invalid credentials
- Empty fields

### 📊 Data-Driven Tests (Variable)
- Parameterized tests for multiple scenarios

---

## Debugging Failed Tests

### 1. Check Screenshot
Failed tests automatically capture screenshots:
```
reports/screenshots/test_login_failed_*.png
```

### 2. View Test Output
```bash
pytest tests/test_admin_login.py -v -s --tb=long
```

### 3. Run Single Test
```bash
pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login -v -s
```

### 4. Check Locators
If element not found, verify your UI selectors:
```python
# In pages/admin/login_page.py
USERNAME_INPUT = "//input[@placeholder='Email' or @id='username']"
```

---

## Project Structure Reference

```
📦 Portal Automation
├── 📄 conftest.py              ← Pytest configuration
├── 📄 pytest.ini               ← Pytest settings
├── 📁 config/
│   └── settings.py            ← App configuration
├── 📁 pages/                  ← Page Object Models
│   ├── base_page.py           ← Base class
│   └── login_page.py          ← Login POM
├── 📁 test_data/              ← Test Data
│   └── login_data.py          ← Login test scenarios
├── 📁 tests/                  ← Test Cases
│   └── test_admin_login.py          ← Login tests
├── 📁 utils/                  ← Utilities
│   └── report_generator.py    ← Report generation
├── 📁 reports/                ← Test Reports (Generated)
│   ├── screenshots/           ← Failure screenshots
│   ├── *.html                 ← HTML reports
│   └── *.json                 ← JSON reports
└── 📄 requirements.txt        ← Dependencies
```

---

## Troubleshooting

### ❌ ModuleNotFoundError: No module named 'playwright'
```bash
pip install -r requirements.txt
playwright install chromium
```

### ❌ Element Not Found
- Verify locators match your application
- Use `self.screenshot()` to debug
- Check that application is running on the correct URL

### ❌ Tests Timeout
- Increase `DEFAULT_TIMEOUT` in `config/settings.py`
- Check if application is slow or unresponsive

### ❌ Reports Not Generated
- Check if `reports/` directory exists
- Verify write permissions: `chmod 755 reports/`
- Check terminal for error messages

---

## Next Steps

1. **✅ Configure & Run**: Update settings and run tests
2. **📊 Review Reports**: Check HTML report in browser
3. **🔧 Add More Tests**: Extend with additional test cases
4. **📱 Multi-Device**: Add different browser types
5. **🤖 CI/CD**: Integrate with GitHub Actions/Jenkins

---

## Tips & Tricks

### Run Tests in Headless Mode (Faster)
```bash
pytest tests/ -v  # Already set to headless in settings
```

### Run Tests with One Worker (Safer)
```bash
pytest tests/ -n 1
```

### Run Tests in Parallel (Faster)
```bash
pytest tests/ -n auto
```

### Generate Allure Report
```bash
pytest tests/ --alluredir=allure-results
allure serve allure-results
```

### Keep Browser Open After Test
Comment out `browser.close()` in `tests/test_admin_login.py` for debugging

---

## Support & Resources

- 📖 **Playwright Docs**: https://playwright.dev/python/
- 🧪 **Pytest Docs**: https://docs.pytest.org/
- 🐛 **GitHub Issues**: Check existing issues for solutions
- 💬 **Community**: Ask on Stack Overflow with tag `playwright`

---

**Ready to automate? Run:** `pytest tests/test_admin_login.py -v` 🚀
