"""Common browser actions. All waiting is explicit; there are no fixed sleeps."""
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver, self.TIMEOUT, ignored_exceptions=(StaleElementReferenceException,)
        )

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def click(self, locator):
        def _click(driver):
            element = EC.element_to_be_clickable(locator)(driver)
            if element:
                element.click()
                return True
            return False

        self.wait.until(_click)

    def type_text(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def text_of(self, locator):
        return self.find(locator).text

    def wait_for_url(self, fragment):
        self.wait.until(EC.url_contains(fragment))
