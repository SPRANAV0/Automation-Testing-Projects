import allure
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.excel_reader import load_cases


@allure.feature("Checkout")
@pytest.mark.checkout
@pytest.mark.parametrize("case", load_cases("Checkout"))
def test_checkout(driver, inventory_page, case):
    allure.dynamic.title(f"{case['Test Case ID']}: {case['Scenario']}")
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    with allure.step("Add all products to the cart"):
        expected_total = inventory_page.add_all_products()
        added = inventory_page.cart_count()
        assert added > 0

    with allure.step("Open the cart and start checkout"):
        inventory_page.open_cart()
        assert cart.item_count() == added
        cart.checkout()

    with allure.step("Submit customer details"):
        checkout.submit_details(case["First Name"], case["Last Name"], case["Postal Code"])

    if case["Expected Result"] == "failure":
        assert checkout.error_message() == case["Expected Error"]
        assert "checkout-step-one.html" in driver.current_url
        return

    with allure.step("Check the item total and place the order"):
        checkout.wait_for_url("checkout-step-two.html")
        assert checkout.item_total() == pytest.approx(expected_total)
        assert checkout.finish() == "Thank you for your order!"

    with allure.step("Return to the products page"):
        checkout.back_home()
        inventory_page.wait_until_loaded()
