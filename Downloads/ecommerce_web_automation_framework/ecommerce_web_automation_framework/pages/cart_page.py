from selenium.webdriver.common.by import By
from .base_page import BasePage


class CartPage(BasePage):
    CART_ROWS = (By.CSS_SELECTOR, ".cart-item-row")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".cart-item-row .product a")
    EMPTY_CART = (By.CSS_SELECTOR, ".no-data")

    def item_names(self):
        rows = self.wait.until(lambda d: d.find_elements(*self.PRODUCT_NAMES))
        return [row.text.strip() for row in rows if row.text.strip()]

    def is_empty(self):
        return bool(self.driver.find_elements(*self.EMPTY_CART))
