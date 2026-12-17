"""
Pytest configuration file.
Defines fixtures, setup, and configuration for test execution.
All browser setup/teardown and report generation happens here.

Runs tests in parallel across multiple browsers: chromium, firefox, webkit
"""

import pytest
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from pages.admin.login_page import LoginPage
from test_data.login_data import LoginTestData
from utils.report_generator import TestReport
from config.settings import settings


# ==========================
# PYTEST HOOKS FOR PARAMETRIZATION
# ==========================

def pytest_generate_tests(metafunc):
    """
    Generate tests for each browser type.
    This makes tests run against all 3 browsers: chromium, firefox, webkit
    """
    if "browser_type" in metafunc.fixturenames:
        # Parametrize all tests to run with 3 different browsers
        metafunc.parametrize("browser_type", ["chromium", "firefox", "webkit"])


# ==========================
# SESSION-LEVEL FIXTURES
# ==========================

@pytest.fixture(scope="session")
def config():
    """Provide configuration for tests - uses settings.py."""
    return {
        "base_url": settings.BASE_URL,  # Use URL from settings
        "headless": settings.HEADLESS,
        "timeout": settings.DEFAULT_TIMEOUT,
        "browsers": ["chromium", "firefox", "webkit"]  # All 3 browsers
    }


@pytest.fixture(scope="session")
def playwright_instance():
    """Initialize Playwright instance once for the entire session."""
    p = sync_playwright().start()
    yield p
    p.stop()


@pytest.fixture
def browser(playwright_instance, browser_type):
    """
    Create browser instance for the specified browser type.
    Parametrized to run with: chromium, firefox, webkit
    """
    if browser_type == "chromium":
        browser = playwright_instance.chromium.launch(headless=settings.HEADLESS)
    elif browser_type == "firefox":
        browser = playwright_instance.firefox.launch(headless=settings.HEADLESS)
    elif browser_type == "webkit":
        browser = playwright_instance.webkit.launch(headless=settings.HEADLESS)
    else:
        raise ValueError(f"Unsupported browser type: {browser_type}")
    
    yield browser
    browser.close()


@pytest.fixture
def browser_type_name(browser_type):
    """Provide browser type name for reporting."""
    return browser_type


@pytest.fixture(scope="session")
def test_report():
    """Create and manage test report for the entire session."""
    report = TestReport("LoginPageTests")
    yield report
    # Generate reports after all tests complete
    report.generate_html_report()
    report.generate_json_report()


# ==========================
# FUNCTION-LEVEL FIXTURES
# ==========================

@pytest.fixture
def context(browser):
    """Create a new browser context for each test."""
    ctx = browser.new_context()
    yield ctx
    ctx.close()


@pytest.fixture
def page(context):
    """Create a new page for each test."""
    page_obj = context.new_page()
    yield page_obj
    page_obj.close()


@pytest.fixture
def login_page(page):
    """Create LoginPage instance for each test."""
    return LoginPage(page)


@pytest.fixture(autouse=True)
def navigate_to_login(login_page, request):
    """
    Automatically navigate to login page before each test.
    Uses BASE_URL from settings.py
    Only for tests that use the navigate_to_login fixture.
    """
    # Skip navigation for admin tests as they handle navigation manually
    if "admin" in request.node.nodeid:
        yield
    else:
        # For old tests, use the navigate_to_login method if available
        if hasattr(login_page, 'navigate_to_login'):
            login_page.navigate_to_login(settings.BASE_URL)
        yield


# ==========================
# PYTEST CONFIGURATION HOOKS
# ==========================

def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "smoke: mark test as a smoke test"
    )
    config.addinivalue_line(
        "markers", "regression: mark test as a regression test"
    )
    config.addinivalue_line(
        "markers", "critical: mark test as critical"
    )
    config.addinivalue_line(
        "markers", "chromium: mark test to run on chromium browser"
    )
    config.addinivalue_line(
        "markers", "firefox: mark test to run on firefox browser"
    )
    config.addinivalue_line(
        "markers", "webkit: mark test to run on webkit browser"
    )


def pytest_collection_modifyitems(config, items):
    """
    Modify test collection - add markers based on test names and browser types.
    This runs after parametrization, so each test will appear 3 times (one per browser).
    """
    for item in items:
        # Add markers based on test names
        if "login" in item.nodeid:
            item.add_marker(pytest.mark.smoke)
            item.add_marker(pytest.mark.critical)
        
        # Add browser-specific markers based on parametrization
        if "chromium" in item.nodeid:
            item.add_marker(pytest.mark.chromium)
        elif "firefox" in item.nodeid:
            item.add_marker(pytest.mark.firefox)
        elif "webkit" in item.nodeid:
            item.add_marker(pytest.mark.webkit)
