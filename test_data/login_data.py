"""
Test data for Login Page Tests.
Contains various test scenarios including valid and invalid credentials.
"""


class LoginTestData:
    """Test data class for login scenarios."""

    # ==========================
    # VALID CREDENTIALS
    # ==========================
    
    VALID_USER = {
        "username": "testuser@example.com",
        "password": "Password123!",
        "description": "Valid credentials for successful login"
    }

    VALID_ADMIN = {
        "username": "admin.portal@yopmail.com",
        "password": "Admin1234!",
        "description": "Admin user credentials"
    }

    # ==========================
    # INVALID CREDENTIALS
    # ==========================
    
    INVALID_PASSWORD = {
        "username": "testuser@example.com",
        "password": "WrongPassword123!",
        "description": "Valid username with incorrect password"
    }

    INVALID_USERNAME = {
        "username": "invaliduser@example.com",
        "password": "Password123!",
        "description": "Invalid username with valid password format"
    }

    EMPTY_CREDENTIALS = {
        "username": "",
        "password": "",
        "description": "Empty username and password fields"
    }

    EMPTY_USERNAME = {
        "username": "",
        "password": "Password123!",
        "description": "Empty username field"
    }

    EMPTY_PASSWORD = {
        "username": "testuser@example.com",
        "password": "",
        "description": "Empty password field"
    }

    # ==========================
    # SQL INJECTION / SECURITY TESTS
    # ==========================
    
    SQL_INJECTION_USERNAME = {
        "username": "' OR '1'='1",
        "password": "' OR '1'='1",
        "description": "SQL injection attempt in credentials"
    }

    SPECIAL_CHARACTERS_USERNAME = {
        "username": "test@!#$%^&*()",
        "password": "Password123!",
        "description": "Special characters in username"
    }

    # ==========================
    # TEST SCENARIOS
    # ==========================

    TEST_SCENARIOS = [
        {
            "name": "Valid Login",
            "credentials": VALID_USER,
            "expected": "success",
            "wait_for_element": "Dashboard or Welcome page"
        },
        {
            "name": "Invalid Password",
            "credentials": INVALID_PASSWORD,
            "expected": "error",
            "expected_message": "Invalid credentials"
        },
        {
            "name": "Invalid Username",
            "credentials": INVALID_USERNAME,
            "expected": "error",
            "expected_message": "Invalid credentials"
        },
        {
            "name": "Empty Credentials",
            "credentials": EMPTY_CREDENTIALS,
            "expected": "error",
            "expected_message": "required"
        },
        {
            "name": "Empty Username",
            "credentials": EMPTY_USERNAME,
            "expected": "error",
            "expected_message": "required"
        },
        {
            "name": "Empty Password",
            "credentials": EMPTY_PASSWORD,
            "expected": "error",
            "expected_message": "required"
        },
    ]

    # ==========================
    # LOGIN PAGE URLS
    # ==========================

    LOGIN_URL = "https://qa.example.com/login"
    DASHBOARD_URL = "https://qa.example.com/dashboard"
    LOGOUT_URL = "https://qa.example.com/logout"

    # ==========================
    # EXPECTED ERROR MESSAGES
    # ==========================

    ERROR_INVALID_CREDENTIALS = "Invalid username or password"
    ERROR_EMPTY_USERNAME = "Username is required"
    ERROR_EMPTY_PASSWORD = "Password is required"
    ERROR_ACCOUNT_LOCKED = "Account is locked"
    ERROR_SESSION_EXPIRED = "Session has expired"


# Helper function to get test data
def get_login_data(data_type: str):
    """
    Get login test data by type.
    
    Args:
        data_type: Type of data to retrieve (e.g., 'valid_user', 'invalid_password')
    
    Returns:
        Dictionary containing username, password, and description
    """
    data_mapping = {
        'valid_user': LoginTestData.VALID_USER,
        'valid_admin': LoginTestData.VALID_ADMIN,
        'invalid_password': LoginTestData.INVALID_PASSWORD,
        'invalid_username': LoginTestData.INVALID_USERNAME,
        'empty_credentials': LoginTestData.EMPTY_CREDENTIALS,
        'empty_username': LoginTestData.EMPTY_USERNAME,
        'empty_password': LoginTestData.EMPTY_PASSWORD,
        'sql_injection': LoginTestData.SQL_INJECTION_USERNAME,
        'special_characters': LoginTestData.SPECIAL_CHARACTERS_USERNAME,
    }
    
    return data_mapping.get(data_type, LoginTestData.VALID_USER)
