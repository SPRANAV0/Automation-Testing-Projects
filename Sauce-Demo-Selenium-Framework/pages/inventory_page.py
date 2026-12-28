from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    PATH = "inventory.html"
    ADD_BUTTONS = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    PRICES = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def wait_until_loaded(self):
        self.wait_for_url(self.PATH)
        self.find(self.CART_LINK)

    def add_all_products(self):
        """Add every listed product to the cart and return the sum of their prices."""
        prices = [float(item.text.lstrip("$")) for item in self.find_all(self.PRICES)]
        button_ids = [button.get_attribute("id") for button in self.find_all(self.ADD_BUTTONS)]
        for button_id in button_ids:
            self.click((By.ID, button_id))
        return round(sum(prices), 2)

    def cart_count(self):
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self):
        self.click(self.CART_LINK)
        self.wait_for_url("cart.html")

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
