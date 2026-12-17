import os
from datetime import datetime
from playwright.sync_api import Page, Locator, expect
from config.settings import settings


class BasePage:
    """
    Base class for all Page Objects. 
    Contains reusable methods for interacting with web elements using Playwright.
    """

    def __init__(self, page: Page):
        self.page = page
        self.default_timeout = settings.DEFAULT_TIMEOUT  

    # ==========================
    # ACTION METHODS
    # ==========================

    def click(self, locator: str, timeout: int = None) -> None:
        """Clicks on an element after waiting for it to be visible and enabled."""
        timeout = timeout or self.default_timeout
        self.page.locator(locator).wait_for(state="visible", timeout=timeout)
        self.page.locator(locator).click()

    def fill(self, locator: str, text: str, timeout: int = None) -> None:
        """Clears the input field and fills it with the provided text."""
        timeout = timeout or self.default_timeout
        self.page.locator(locator).wait_for(state="visible", timeout=timeout)
        self.page.locator(locator).fill(text)

    def select_option(self, locator: str, value: str) -> None:
        """Selects an option in a <select> dropdown by value or label."""
        self.page.locator(locator).select_option(value)

    def hover(self, locator: str) -> None:
        """Hovers over an element."""
        self.page.locator(locator).hover()

    def press(self, locator: str, key: str) -> None:
        """Presses a specific keyboard key (e.g., 'Enter', 'Tab') on an element."""
        self.page.locator(locator).press(key)

    def scroll_into_view(self, locator: str) -> None:
        """Scrolls the element into the visible viewport."""
        self.page.locator(locator).scroll_into_view_if_needed()

    # ==========================
    # GETTER METHODS
    # ==========================

    def get_text(self, locator: str) -> str:
        """Returns the inner text of an element."""
        return self.page.locator(locator).inner_text()

    def get_attribute(self, locator: str, attribute_name: str) -> str:
        """Returns the value of a specific attribute (e.g., 'href', 'value')."""
        return self.page.locator(locator).get_attribute(attribute_name)

    def get_title(self) -> str:
        """Returns the title of the current page."""
        return self.page.title()

    def get_current_url(self) -> str:
        """Returns the current URL of the browser."""
        return self.page.url

    # ==========================
    # STATE/VERIFICATION METHODS
    # ==========================

    def is_visible(self, locator: str) -> bool:
        """Returns True if element is visible, False otherwise."""
        return self.page.locator(locator).is_visible()

    def is_enabled(self, locator: str) -> bool:
        """Returns True if element is enabled, False otherwise."""
        return self.page.locator(locator).is_enabled()

    # ==========================
    # WAIT METHODS
    # ==========================

    def wait_for_element(self, locator: str, state: str = "visible", timeout: int = None) -> None:
        """
        Waits for an element to reach a specific state.
        States: 'attached', 'detached', 'hidden', 'visible'
        """
        timeout = timeout or self.default_timeout
        self.page.locator(locator).wait_for(state=state, timeout=timeout)

    def wait_for_url(self, url_pattern: str, timeout: int = None) -> None:
        """Waits until the page URL matches the provided pattern (string or regex)."""
        timeout = timeout or self.default_timeout
        self.page.wait_for_url(url_pattern, timeout=timeout)

    # ==========================
    # UTILITY METHODS
    # ==========================

    def screenshot(self, file_name: str = None) -> str:
        """
        Takes a screenshot and saves it in the reports/screenshots folder.
        Returns the full path of the saved screenshot.
        """
        if not file_name:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"screenshot_{timestamp}.png"

        # Ensure the screenshots directory exists
        directory = os.path.join("reports", "screenshots")
        os.makedirs(directory, exist_ok=True)

        file_path = os.path.join(directory, file_name)
        self.page.screenshot(path=file_path, full_page=True)
        return file_path