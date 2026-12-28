"""The three checkout screens: customer details, order overview and confirmation."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    FINISH_BUTTON = (By.ID, "finish")
    CONFIRMATION = (By.CLASS_NAME, "complete-header")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    def submit_details(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)

    def error_message(self):
        return self.text_of(self.ERROR)

    def item_total(self):
        return float(self.text_of(self.ITEM_TOTAL).split("$")[1])

    def finish(self):
        self.click(self.FINISH_BUTTON)
        return self.text_of(self.CONFIRMATION)

    def back_home(self):
        self.click(self.BACK_HOME_BUTTON)
