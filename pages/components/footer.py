"""Footer component page object.

Encapsulates the shared site footer.
"""

from playwright.sync_api import Page


class Footer:
    """Site footer component."""

    def __init__(self, page: Page):
        self.page = page
        self.copyright = page.get_by_test_id("footer-copyright")
        self.version = page.get_by_test_id("footer-version")
        self.docs_link = page.get_by_role("link", name="Documentation")
        self.support_link = page.get_by_role("link", name="Support")

    # --- Verification ---

    def is_visible(self) -> bool:
        """Return True when the footer copyright text is visible."""
        return self.copyright.is_visible()

    def get_copyright_text(self) -> str:
        """Return the copyright text shown in the footer."""
        return self.copyright.inner_text()

    def get_version(self) -> str:
        """Return the application version shown in the footer."""
        return self.version.inner_text()