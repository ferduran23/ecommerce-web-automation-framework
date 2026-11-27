from selenium.webdriver.common.by import By
from .base_page import BasePage


class HomePage(BasePage):
    SEARCH_INPUT = (By.ID, "small-searchterms")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button.search-box-button")
    LOGIN_LINK = (By.CSS_SELECTOR, "a.ico-login")
    REGISTER_LINK = (By.CSS_SELECTOR, "a.ico-register")
    CART_LINK = (By.CSS_SELECTOR, "a.ico-cart")

    def load(self, base_url):
        self.open(base_url)
        return self

    def go_to_login(self):
        self.click(self.LOGIN_LINK)

    def go_to_register(self):
        self.click(self.REGISTER_LINK)

    def search(self, product_name):
        self.type(self.SEARCH_INPUT, product_name)
        self.click(self.SEARCH_BUTTON)

    def go_to_cart(self):
        self.click(self.CART_LINK)
