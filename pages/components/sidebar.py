"""Sidebar component page object.

Encapsulates the navigation sidebar shown on admin pages.
"""

from playwright.sync_api import Page


class Sidebar:
    """Sidebar navigation component."""

    def __init__(self, page: Page):
        self.page = page
        # Navigation items
        self.dashboard = page.get_by_role("link", name="Dashboard")
        self.bugs = page.get_by_role("link", name="Bugs")
        self.test_cases = page.get_by_role("link", name="Test Cases")
        self.executions = page.get_by_role("link", name="Executions")
        self.reports = page.get_by_role("link", name="Reports")
        self.settings = page.get_by_role("link", name="Settings")
        # Toggle
        self.collapse_button = page.get_by_test_id("sidebar-collapse")
        # Branding
        self.brand = page.get_by_test_id("sidebar-brand")

    # --- Actions ---

    def click_dashboard(self) -> None:
        """Navigate to Dashboard via the sidebar."""
        self.dashboard.click()

    def click_bugs(self) -> None:
        """Navigate to Bugs via the sidebar."""
        self.bugs.click()

    def click_test_cases(self) -> None:
        """Navigate to Test Cases via the sidebar."""
        self.test_cases.click()

    def click_executions(self) -> None:
        """Navigate to Executions via the sidebar."""
        self.executions.click()

    def click_reports(self) -> None:
        """Navigate to Reports via the sidebar."""
        self.reports.click()

    def click_settings(self) -> None:
        """Navigate to Settings via the sidebar."""
        self.settings.click()

    def collapse(self) -> None:
        """Collapse the sidebar."""
        self.collapse_button.click()

    # --- Verification ---

    def is_visible(self) -> bool:
        """Return True when the sidebar brand is visible."""
        return self.brand.is_visible()

    def is_nav_item_visible(self, name: str) -> bool:
        """Return True when the named navigation item is visible."""
        return self.page.get_by_role("link", name=name).is_visible()