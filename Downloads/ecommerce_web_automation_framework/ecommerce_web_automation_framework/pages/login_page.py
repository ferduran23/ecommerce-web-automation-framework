from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button.login-button")
    VALIDATION_SUMMARY = (By.CSS_SELECTOR, ".message-error, .validation-summary-errors")
    ACCOUNT_LINK = (By.CSS_SELECTOR, "a.ico-account")

    def load(self, base_url):
        self.open(f"{base_url}/login")
        return self

    def login(self, email, password):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def error_message(self):
        return self.text(self.VALIDATION_SUMMARY)
