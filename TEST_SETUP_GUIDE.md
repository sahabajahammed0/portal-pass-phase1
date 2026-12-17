# Login Page Automation Tests

This project implements automated tests for a login page using the **Page Object Model (POM)** pattern with Playwright and Pytest.

## Project Structure

```
project_root/
├── pages/
│   ├── base_page.py           # Base class with common methods
│   ├── login_page.py          # Login page POM implementation
│   └── __init__.py
├── test_data/
│   ├── login_data.py          # Test data for login scenarios
│   └── __init__.py
├── tests/
│   ├── test_admin_login.py          # Login test cases
│   └── __init__.py
├── utils/
│   ├── report_generator.py    # HTML and JSON report generation
│   └── __init__.py
├── config/
│   └── settings.py            # Application configuration
├── reports/                   # Generated test reports
│   └── screenshots/           # Test failure screenshots
├── conftest.py               # Pytest configuration and fixtures
└── pytest.ini                # Pytest configuration file
```

## Page Object Model (POM) Architecture

### BasePage (`pages/base_page.py`)
Contains all common actions performed on web pages:
- **Action Methods**: `click()`, `fill()`, `hover()`, `press()`, `scroll_into_view()`
- **Getter Methods**: `get_text()`, `get_attribute()`, `get_title()`, `get_current_url()`
- **Verification Methods**: `is_visible()`, `is_enabled()`
- **Wait Methods**: `wait_for_element()`, `wait_for_url()`
- **Utility Methods**: `screenshot()`

### LoginPage (`pages/admin/login_page.py`)
Implements login-specific functionality:
- **Locators**: Defined as class attributes for all UI elements
- **Login Actions**: `enter_username()`, `enter_password()`, `click_login_button()`
- **Login Workflows**: `login()` - Complete login process
- **Verification Methods**: Check visibility of elements, error messages, login success

### Test Data (`test_data/login_data.py`)
Contains test scenarios:
- **Valid Credentials**: `VALID_USER`, `VALID_ADMIN`
- **Invalid Credentials**: `INVALID_PASSWORD`, `INVALID_USERNAME`
- **Empty Fields**: Various combinations of empty fields
- **Security Tests**: SQL injection attempts, special characters
- **Helper Function**: `get_login_data()` to retrieve test data by type

### Test Cases (`tests/test_admin_login.py`)
Comprehensive test suite including:
- UI verification tests
- Valid login tests
- Invalid credential tests
- Empty field tests
- Data-driven parameterized tests
- Automatic report generation with screenshots

### Report Generator (`utils/report_generator.py`)
Generates test execution reports:
- **HTML Reports**: Beautiful, interactive test result dashboard
- **JSON Reports**: Machine-readable test data for CI/CD integration

## Test Cases Included

### UI Verification
- ✅ Login page loads with all required elements
- ✅ Page has correct title

### Valid Login
- ✅ Successful login with valid credentials
- ✅ Login with "Remember Me" checkbox

### Invalid Credentials
- ✅ Invalid password rejection
- ✅ Invalid username rejection

### Empty Fields
- ✅ Empty username validation
- ✅ Empty password validation
- ✅ Empty credentials validation

### Data-Driven Tests
- ✅ Parameterized tests for multiple scenarios
- ✅ Automatic test variation

## Setup and Installation

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Update Settings (if needed)
Edit `config/settings.py` to configure:
- Base URL
- Browser type
- Timeouts
- Screenshot/Video settings

### 3. Update Test Data
Edit `test_data/login_data.py` to use actual credentials:
```python
VALID_USER = {
    "username": "your_username@example.com",
    "password": "your_password",
    "description": "Valid credentials"
}
```

### 4. Update Locators (if needed)
Edit `pages/admin/login_page.py` to match your application's UI:
```python
USERNAME_INPUT = "//input[@id='username']"  # Update selectors
PASSWORD_INPUT = "//input[@id='password']"
LOGIN_BUTTON = "//button[@type='submit']"
```

## Running Tests

### Run All Tests
```bash
pytest tests/
```

### Run Specific Test File
```bash
pytest tests/test_admin_login.py -v
```

### Run Specific Test
```bash
pytest tests/test_admin_login.py::TestLogin::test_valid_admin_login -v
```

### Run Tests with Specific Marker
```bash
pytest -m smoke        # Run smoke tests
pytest -m critical     # Run critical tests
pytest -m regression   # Run regression tests
```

### Run Tests in Headless Mode
```bash
pytest tests/ --headless
``` 

### Generate HTML Report
Reports are automatically generated after test execution:
```
reports/LoginPageTests_<timestamp>.html
```

### Generate JSON Report
```
reports/LoginPageTests_<timestamp>.json
```

## Test Report Features

### HTML Report Includes:
- 📊 Summary statistics (passed/failed/skipped)
- ⏱️ Execution duration
- 📝 Detailed test results
- 🔗 Links to failure screenshots
- 🎨 Color-coded status indicators
- 📱 Responsive design

### JSON Report Includes:
- Complete test execution metadata
- Test results with timestamps
- Machine-readable format for CI/CD integration

## Key Features

### ✨ Page Object Model Benefits
- Maintainable code - element locators in one place
- Reusable methods across tests
- Better separation of concerns
- Easy to update when UI changes

### 🛡️ Comprehensive Test Coverage
- Functional testing
- Validation testing
- Error handling
- Security testing

### 📸 Automatic Evidence Collection
- Screenshots on test failure
- Timestamps for all test actions
- Error messages captured

### 📊 Professional Reporting
- Beautiful HTML reports
- Machine-readable JSON reports
- Metrics and trends
- Easy sharing and archiving

## Best Practices Implemented

1. **Page Object Model**: All UI interactions encapsulated in page classes
2. **Test Data Management**: Centralized, reusable test data
3. **Configuration Management**: Settings in one place
4. **Screenshot on Failure**: Automatic evidence collection
5. **Report Generation**: Automatic report creation after test runs
6. **Markers and Organization**: Tests organized with pytest markers
7. **Parametrized Tests**: Data-driven test execution
8. **Type Hints**: Clear parameter and return types (where applicable)

## Extending the Framework

### Add a New Page
1. Create a new class inheriting from `BasePage`
2. Define locators as class attributes
3. Add page-specific methods

Example:
```python
from pages.base_page import BasePage

class DashboardPage(BasePage):
    WELCOME_MESSAGE = "//h1[contains(text(), 'Welcome')]"
    
    def is_user_logged_in(self):
        return self.is_visible(self.WELCOME_MESSAGE)
```

### Add New Test Data
Add test scenarios to `test_data/login_data.py`:
```python
NEW_SCENARIO = {
    "username": "test@example.com",
    "password": "password123",
    "description": "Test scenario description"
}
```

### Create New Tests
Add test methods to `tests/test_admin_login.py`:
```python
def test_new_scenario(self):
    """Test description."""
    # Your test implementation
```

## Troubleshooting

### Tests Not Running
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check that Playwright is properly installed: `playwright install`

### Element Not Found
- Verify locators in `pages/admin/login_page.py` match your application
- Use `self.screenshot()` to debug and see current state

### Reports Not Generated
- Check `reports/` directory exists
- Ensure write permissions to reports directory
- Check terminal output for error messages

## CI/CD Integration

The automated report generation makes this framework perfect for CI/CD pipelines:

```yaml
# Example GitHub Actions workflow
- name: Run Tests
  run: pytest tests/ --tb=short

- name: Generate Report
  if: always()
  run: echo "Reports available in reports/ directory"

- name: Upload Reports
  uses: actions/upload-artifact@v2
  with:
    name: test-reports
    path: reports/
```

## Configuration Files

### pytest.ini
```ini
[pytest]
minversion = 7.0
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
```

### config/settings.py
```python
class Settings:
    BASE_URL = "https://qa.example.com"
    DEFAULT_TIMEOUT = 30_000
    BROWSER = "chromium"
    HEADLESS = True
```

## Next Steps

1. ✅ Update locators for your application
2. ✅ Add valid test credentials to `login_data.py`
3. ✅ Run tests: `pytest tests/`
4. ✅ Check generated reports in `reports/` directory
5. ✅ Expand with additional page objects for other workflows

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the test output and screenshots
3. Verify locators match your application UI
4. Check Playwright documentation: https://playwright.dev/python/

---

**Happy Testing! 🚀**
