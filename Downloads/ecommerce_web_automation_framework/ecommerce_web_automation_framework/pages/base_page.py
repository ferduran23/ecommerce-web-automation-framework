from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, value, clear=True):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        if clear:
            element.clear()
        element.send_keys(value)
        return element

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def all_visible(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def text(self, locator):
        return self.visible(locator).text
