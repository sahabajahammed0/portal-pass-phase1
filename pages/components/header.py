"""Header component page object.

Encapsulates the shared site/app header that appears across pages.
"""

from playwright.sync_api import Page


class Header:
    """Header component with logo, navigation links, and user menu."""

    def __init__(self, page: Page):
        self.page = page
        # Brand / logo
        self.logo = page.get_by_test_id("header-logo")
        self.logo_alt = page.get_by_role("img", name="Logo")
        # Navigation links
        self.dashboard_link = page.get_by_role("link", name="Dashboard")
        self.bugs_link = page.get_by_role("link", name="Bugs")
        self.reports_link = page.get_by_role("link", name="Reports")
        # User menu
        self.user_menu = page.get_by_test_id("header-user-menu")
        self.logout_button = page.get_by_role("menuitem", name="Logout")
        self.profile_button = page.get_by_role("menuitem", name="Profile")

    # --- Actions ---

    def click_logo(self) -> None:
        """Click the header logo to return home."""
        self.logo.click()

    def click_dashboard(self) -> None:
        """Navigate to the Dashboard from the header."""
        self.dashboard_link.click()

    def click_bugs(self) -> None:
        """Navigate to the Bugs page from the header."""
        self.bugs_link.click()

    def click_reports(self) -> None:
        """Navigate to the Reports page from the header."""
        self.reports_link.click()

    def logout(self) -> None:
        """Log the current user out via the header menu."""
        self.user_menu.click()
        self.logout_button.click()

    # --- Verification ---

    def is_visible(self) -> bool:
        """Return True when the header logo is visible."""
        return self.logo.is_visible()

    def is_user_menu_visible(self) -> bool:
        """Return True when the user menu is visible."""
        return self.user_menu.is_visible()