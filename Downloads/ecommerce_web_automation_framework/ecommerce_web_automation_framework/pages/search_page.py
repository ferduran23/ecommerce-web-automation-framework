from selenium.webdriver.common.by import By
from .base_page import BasePage


class SearchPage(BasePage):
    PAGE_TITLE = (By.CSS_SELECTOR, ".page-title h1")
    PRODUCT_ITEMS = (By.CSS_SELECTOR, ".product-item")
    NO_RESULTS = (By.CSS_SELECTOR, ".no-result")

    def title(self):
        return self.text(self.PAGE_TITLE)

    def products(self):
        return self.all_visible(self.PRODUCT_ITEMS)

    def has_no_results_message(self):
        return bool(self.driver.find_elements(*self.NO_RESULTS))
