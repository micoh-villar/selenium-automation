"""
============================================================
 conftest.py
============================================================

WHAT THIS FILE IS FOR
----------------------
- Central place for PyTest fixtures shared across all tests.
- Responsible for:
  - INITIALIZING the Selenium WebDriver before each test.
  - TEARING DOWN (quitting) the WebDriver after each test.
  - Providing configuration fixtures like `base_url`.

WHAT YOU SHOULD EDIT
--------------------
- You MAY:
  - Add new fixtures (e.g., page object factories).
  - Adjust the WebDriver options (headless mode, window size, etc.).

WHAT YOU SHOULD NOT EDIT
------------------------
- DO NOT INITIALIZE WEBDRIVER INSIDE INDIVIDUAL TEST FILES.
  - Always use the `driver` fixture defined here.
- DO NOT REMOVE THE `driver` OR `base_url` FIXTURES.
"""

from __future__ import annotations

import os
import logging
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions

from config.settings import (
    DEFAULT_BASE_URL,
    DEFAULT_BROWSER,
)


# ============================================================
# INTERNAL HELPERS (DO NOT MODIFY UNLESS NECESSARY)
# ============================================================


def _create_chrome_driver() -> webdriver.Chrome:
    """
    Create and configure a Chrome WebDriver instance.

    REQUIREMENTS:
    - Google Chrome must be installed.
    - Selenium 4+ is recommended, which can auto-manage drivers.
    """
    options = ChromeOptions()

    # NOTE:
    # - Add "--headless=new" to run in headless mode if desired.
    # - Example:
    #   options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver


# ============================================================
# PYTEST FIXTURES
# ============================================================


@pytest.fixture(scope="session")
def base_url() -> str:
    """
    Base URL fixture.

    - Tests should use this instead of hardcoding URLs.
    - Value is configured in `config/settings.py`.
    """
    return DEFAULT_BASE_URL


@pytest.fixture(scope="function")
def driver() -> webdriver.Remote:
    """
    WebDriver fixture.

    - Initializes the WebDriver BEFORE each test function.
    - Quits the WebDriver AFTER each test function.
    - Uses Chrome as the default browser (configurable).

    IMPORTANT:
    - DO NOT INITIALIZE WEBDRIVER INSIDE TEST FILES.
      Always depend on this fixture instead:

      def test_example(driver):
          driver.get("https://example.com")
    """
    if DEFAULT_BROWSER.lower() != "chrome":
        raise ValueError(
            f"Only 'chrome' browser is supported in this template. "
            f"Configured value: {DEFAULT_BROWSER}"
        )

    driver_instance = _create_chrome_driver()
    try:
        yield driver_instance
    finally:
        driver_instance.quit()
