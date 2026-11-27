from selenium.webdriver.common.by import By
from .base_page import BasePage


class RegisterPage(BasePage):
    REGISTER_BUTTON = (By.ID, "register-button")
    VALIDATION_ERRORS = (By.CSS_SELECTOR, ".field-validation-error, .validation-summary-errors")
    FIRST_NAME = (By.ID, "FirstName")
    LAST_NAME = (By.ID, "LastName")
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    CONFIRM_PASSWORD = (By.ID, "ConfirmPassword")

    def load(self, base_url):
        self.open(f"{base_url}/register")
        return self

    def submit_empty_form(self):
        self.click(self.REGISTER_BUTTON)

    def validation_messages(self):
        return [element.text.strip() for element in self.driver.find_elements(*self.VALIDATION_ERRORS)
                if element.is_displayed() and element.text.strip()]
