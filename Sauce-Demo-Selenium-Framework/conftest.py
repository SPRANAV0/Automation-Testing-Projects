"""Shared pytest fixtures, command line options and reporting hooks."""
from pathlib import Path
import re

import allure
import pytest
from selenium import webdriver

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

DEFAULT_URL = "https://www.saucedemo.com/"
SCREENSHOT_DIR = Path(__file__).parent / "reports" / "screenshots"


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome without a window.")
    parser.addoption("--app-url", default=DEFAULT_URL, help="Address of the application under test.")


@pytest.fixture
def driver(request):
    """A fresh Chrome session for every test, so tests never share state."""
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    # Chrome's "password found in a data breach" popup blocks clicks on this demo site.
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def login_page(driver, request):
    page = LoginPage(driver)
    page.open(request.config.getoption("--app-url"))
    return page


@pytest.fixture
def inventory_page(driver, login_page):
    """Start the test already logged in as the standard user."""
    login_page.login("standard_user", "secret_sauce")
    page = InventoryPage(driver)
    page.wait_until_loaded()
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot and attach it to Allure when a test fails."""
    outcome = yield
    report = outcome.get_result()
    browser = item.funcargs.get("driver")
    if report.when == "call" and report.failed and browser:
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        name = re.sub(r"[^\w-]+", "_", item.name).strip("_")
        png = browser.get_screenshot_as_png()
        (SCREENSHOT_DIR / f"{name}.png").write_bytes(png)
        allure.attach(png, name=name, attachment_type=allure.attachment_type.PNG)
