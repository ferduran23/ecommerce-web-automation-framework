from selenium.webdriver.common.by import By
from .base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART = (By.CSS_SELECTOR, "button.add-to-cart-button")
    PRODUCT_TITLE = (By.CSS_SELECTOR, ".product-name h1")
    SUCCESS_NOTIFICATION = (By.CSS_SELECTOR, "#bar-notification .content")

    def title(self):
        return self.text(self.PRODUCT_TITLE)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)
