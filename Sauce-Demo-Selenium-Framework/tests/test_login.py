import allure
import pytest

from pages.inventory_page import InventoryPage
from utils.excel_reader import load_cases


@allure.feature("Login")
@pytest.mark.login
@pytest.mark.parametrize("case", load_cases("Login"))
def test_login(driver, login_page, case):
    allure.dynamic.title(f"{case['Test Case ID']}: {case['Scenario']}")

    login_page.login(case["Username"], case["Password"])

    if case["Expected Result"] == "success":
        InventoryPage(driver).wait_until_loaded()
    else:
        assert login_page.error_message() == case["Expected Error"]
        assert "inventory.html" not in driver.current_url


@allure.feature("Login")
@allure.title("Logged in user can log out")
@pytest.mark.login
@pytest.mark.smoke
def test_logout(inventory_page, login_page):
    inventory_page.logout()

    assert login_page.is_displayed()
