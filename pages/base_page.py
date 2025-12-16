"""
============================================================
 base_page.py
============================================================

WHAT THIS FILE IS FOR
----------------------
- Defines the BasePage class used by all Page Object classes.
- Centralizes common Selenium helpers:
  - Navigation
  - Explicit waits
  - Common actions (click, type text, get text, etc.)

WHAT YOU SHOULD EDIT
--------------------
- You MAY:
  - Add new reusable helper methods that are generic and applicable
    across multiple pages (for example, scrolling helpers).

WHAT YOU SHOULD NOT EDIT
------------------------
- DO NOT REMOVE OR RENAME EXISTING METHODS OR PARAMETERS.
- DO NOT CHANGE HOW THE DRIVER OR WebDriverWait ARE INITIALIZED.
- Test-specific or page-specific logic SHOULD LIVE in individual
  page classes, not in this base class.
"""

from __future__ import annotations

from typing import Tuple, Any

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.settings import (
    DEFAULT_BASE_URL,
    DEFAULT_WAIT_TIMEOUT,
)


class BasePage:
    """
    Base class for all Page Objects.

    - Stores a reference to the Selenium WebDriver.
    - Provides a configured WebDriverWait using explicit waits only.
    - Exposes helper methods for common user interactions.
    """

    def __init__(
        self,
        driver: WebDriver,
        base_url: str | None = None,
        timeout: int = DEFAULT_WAIT_TIMEOUT,
    ) -> None:
        # DO NOT MODIFY THIS INITIALIZATION LOGIC
        self.driver: WebDriver = driver
        self.base_url: str = base_url or DEFAULT_BASE_URL
        self.wait: WebDriverWait = WebDriverWait(self.driver, timeout)

    # =========================================================
    # NAVIGATION HELPERS
    # =========================================================

    def open(self, path: str = "") -> None:
        """
        Open a URL constructed from the base_url and an optional path.

        Example:
            self.open("/login")
        """
        # DO NOT CHANGE THIS METHOD SIGNATURE
        url = self.base_url.rstrip("/") + "/" + path.lstrip("/")
        self.driver.get(url)

    # =========================================================
    # LOW-LEVEL ELEMENT HELPERS (EXPLICIT WAITS ONLY)
    # =========================================================

    def _wait_for_visible(self, locator: Tuple[str, str]) -> WebElement:
        """
        Wait until the element located by 'locator' is visible.

        - Uses explicit wait only (no implicit waits).
        - Returns the WebElement once it is visible.

        locator: A tuple like (By.ID, "username") defined in locators.
        """
        return self.wait.until(EC.visibility_of_element_located(locator))

    def _wait_for_clickable(self, locator: Tuple[str, str]) -> WebElement:
        """
        Wait until the element located by 'locator' is clickable.
        """
        return self.wait.until(EC.element_to_be_clickable(locator))

    # =========================================================
    # USER ACTION HELPERS
    # =========================================================

    def click(self, locator: Tuple[str, str]) -> None:
        """
        Click an element after waiting for it to be clickable.

        - Tests and Page Objects should call this helper instead
          of interacting directly with WebDriver when possible.
        """
        element = self._wait_for_clickable(locator)
        element.click()

    def type_text(
        self,
        locator: Tuple[str, str],
        text: str,
        clear_first: bool = True,
    ) -> None:
        """
        Type text into an input element.

        Parameters:
            locator: Element locator tuple.
            text: Text to input.
            clear_first: If True, clear the field before typing.
        """
        element = self._wait_for_visible(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator: Tuple[str, str]) -> str:
        """
        Get visible text from an element.
        """
        element = self._wait_for_visible(locator)
        return element.text.strip()

    def is_visible(self, locator: Tuple[str, str]) -> bool:
        """
        Check if an element is visible on the page.

        NOTE:
        - Returns True if element becomes visible within the timeout.
        - Returns False if element does not become visible in time.
        """
        try:
            self._wait_for_visible(locator)
            return True
        except Exception:
            return False

    # =========================================================
    # GENERIC WAIT HELPER
    # =========================================================

    def wait_until(self, condition, message: str | None = None) -> Any:
        """
        Generic wrapper around WebDriverWait.until.

        - Use this for specialized conditions that are not covered
          by the simple helpers above.
        - This still enforces explicit waits only.
        """
        return self.wait.until(condition, message)
