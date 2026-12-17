"""
Admin Login Tests using the actual application UI.
Tests login functionality with real admin credentials.

Fixtures are provided by conftest.py - this module contains ONLY test logic.
"""

import pytest
import time
from pages.admin.login_page import LoginPage
from test_data.login_data import LoginTestData


class TestAdminLogin:
    """Test class for Admin Login Page functionality."""

    # ==========================
    # UI VERIFICATION TESTS
    # ==========================

    def test_admin_login_page_loads(self, browser, test_report, browser_type_name):
        """Test that admin login page loads with all required elements."""
        start_time = time.time()
        
        try:
            from config.settings import settings
            
            # Create a new context and page for this test
            context = browser.new_context()
            page = context.new_page()
            
            # Navigate to login page
            page.goto(settings.BASE_URL, wait_until="networkidle")
            
            # Create login page object
            login_page = LoginPage(page)
            
            # Verify login page is visible
            login_page.sign_in_to_be_visiable()
            login_page.forgot_password_btn_visiable()
            
            duration = time.time() - start_time
            test_report.add_test_result("test_admin_login_page_loads", "PASSED", duration, 
                                       browser_type=browser_type_name, browser_version=browser_type_name.capitalize())
            
            page.close()
            context.close()
        except Exception as e:
            duration = time.time() - start_time
            test_report.add_test_result(
                "test_admin_login_page_loads", "FAILED", duration, str(e),
                browser_type=browser_type_name, browser_version=browser_type_name.capitalize()
            )
            pytest.fail(f"Login page failed to load: {str(e)}")

    # ==========================
    # ADMIN LOGIN TESTS
    # ==========================

    def test_valid_admin_login(self, browser, test_report, browser_type_name):
        """Test successful login with valid admin credentials."""
        start_time = time.time()
        
        try:
            from config.settings import settings
            
            # Create a new context and page for this test
            context = browser.new_context()
            page = context.new_page()
            
            # Navigate to login page
            page.goto(settings.BASE_URL, wait_until="networkidle")
            
            # Create login page object
            login_page = LoginPage(page)
            
            # Get admin credentials
            credentials = LoginTestData.VALID_ADMIN
            
            print(f"\n{'='*60}")
            print(f"Testing Admin Login")
            print(f"URL: {settings.BASE_URL}")
            print(f"Email: {credentials['username']}")
            print(f"Browser: {browser_type_name}")
            print(f"{'='*60}")
            
            # Verify login page is loaded
            login_page.sign_in_to_be_visiable()
            
            # Perform login
            login_page.login(
                username=credentials["username"],
                password=credentials["password"]
            )
            
            # Wait for dashboard to load
            page.wait_for_timeout(3000)
            
            # Verify successful login by checking for dashboard heading
            login_page.admin_dashboard_visable()
            
            print(f"✓ Admin login successful!")
            print(f"{'='*60}\n")
            
            duration = time.time() - start_time
            test_report.add_test_result("test_valid_admin_login", "PASSED", duration,
                                       browser_type=browser_type_name, browser_version=browser_type_name.capitalize())
            
            page.close()
            context.close()
        except Exception as e:
            duration = time.time() - start_time
            error_msg = f"Admin login failed: {str(e)}"
            print(f"\n✗ {error_msg}")
            test_report.add_test_result(
                "test_valid_admin_login", "FAILED", duration, error_msg,
                browser_type=browser_type_name, browser_version=browser_type_name.capitalize()
            )
            pytest.fail(error_msg)

    def test_invalid_password_admin_login(self, browser, test_report, browser_type_name):
        """Test login with valid email but incorrect password."""
        start_time = time.time()
        
        try:
            from config.settings import settings
            
            # Create a new context and page for this test
            context = browser.new_context()
            page = context.new_page()
            
            # Navigate to login page
            page.goto(settings.BASE_URL, wait_until="networkidle")
            
            # Create login page object
            login_page = LoginPage(page)
            
            # Get credentials with wrong password
            email = LoginTestData.VALID_ADMIN["username"]
            wrong_password = "WrongPassword123!"
            
            print(f"\nTesting login with wrong password...")
            
            # Verify login page is loaded
            login_page.sign_in_to_be_visiable()
            
            # Attempt login with wrong password
            login_page.login(username=email, password=wrong_password)
            
            # Wait for error response
            page.wait_for_timeout(2000)
            
            # Verify we're still on login page (not dashboard)
            try:
                login_page.admin_dashboard_visable()
                # If dashboard is visible, login succeeded (bad - test should fail)
                raise Exception("Login succeeded with wrong password (should have failed)")
            except AssertionError:
                # Expected - we should NOT see dashboard
                pass
            
            duration = time.time() - start_time
            test_report.add_test_result("test_invalid_password_admin_login", "PASSED", duration,
                                       browser_type=browser_type_name, browser_version=browser_type_name.capitalize())
            
            page.close()
            context.close()
        except Exception as e:
            duration = time.time() - start_time
            error_msg = f"Invalid password test failed: {str(e)}"
            test_report.add_test_result(
                "test_invalid_password_admin_login", "FAILED", duration, error_msg,
                browser_type=browser_type_name, browser_version=browser_type_name.capitalize()
            )
            pytest.fail(error_msg)

    def test_empty_credentials_admin_login(self, browser, test_report, browser_type_name):
        """Test login with empty credentials."""
        start_time = time.time()
        
        try:
            from config.settings import settings
            
            # Create a new context and page for this test
            context = browser.new_context()
            page = context.new_page()
            
            # Navigate to login page
            page.goto(settings.BASE_URL, wait_until="networkidle")
            
            # Create login page object
            login_page = LoginPage(page)
            
            print(f"\nTesting login with empty credentials...")
            
            # Verify login page is loaded
            login_page.sign_in_to_be_visiable()
            
            # Attempt login without entering credentials
            login_page.login(username="", password="")
            
            # Wait for response
            page.wait_for_timeout(2000)
            
            # Verify we're still on login page
            try:
                login_page.admin_dashboard_visable()
                # If dashboard is visible, login succeeded (bad)
                raise Exception("Login succeeded with empty credentials (should have failed)")
            except AssertionError:
                # Expected - we should NOT see dashboard
                pass
            
            duration = time.time() - start_time
            test_report.add_test_result("test_empty_credentials_admin_login", "PASSED", duration,
                                       browser_type=browser_type_name, browser_version=browser_type_name.capitalize())
            
            page.close()
            context.close()
        except Exception as e:
            duration = time.time() - start_time
            error_msg = f"Empty credentials test failed: {str(e)}"
            test_report.add_test_result(
                "test_empty_credentials_admin_login", "FAILED", duration, error_msg,
                browser_type=browser_type_name, browser_version=browser_type_name.capitalize()
            )
            pytest.fail(error_msg)
