import pytest
from pages.home_page import HomePage
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_with_valid_credentials(driver, config):
    if not config["email"] or not config["password"]:
        pytest.skip("Set TEST_EMAIL and TEST_PASSWORD in your .env file first.")

    HomePage(driver).load(config["base_url"]).go_to_login()
    login = LoginPage(driver, config["timeout"])
    login.login(config["email"], config["password"])

    # Successful login should expose the account link in the header.
    assert login.visible(login.ACCOUNT_LINK).is_displayed()


@pytest.mark.negative
def test_login_with_invalid_credentials_shows_error(driver, config):
    login = LoginPage(driver, config["timeout"]).load(config["base_url"])
    login.login("invalid_user_qa@example.com", "WrongPassword123!")

    error = login.visible(login.VALIDATION_SUMMARY).text.lower()
    assert "unsuccessful" in error or "incorrect" in error or "not registered" in error
