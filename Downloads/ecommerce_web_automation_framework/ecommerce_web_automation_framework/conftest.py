import os
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

load_dotenv()


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=os.getenv("BROWSER", "chrome"))
    parser.addoption("--headless", action="store_true", default=os.getenv("HEADLESS", "false").lower() == "true")


@pytest.fixture
def config():
    return {
        "base_url": os.getenv("BASE_URL", "https://demo.nopcommerce.com").rstrip("/"),
        "email": os.getenv("TEST_EMAIL", ""),
        "password": os.getenv("TEST_PASSWORD", ""),
        "timeout": int(os.getenv("TIMEOUT", "10")),
    }


@pytest.fixture
def driver(request, config):
    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    if browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        options.add_argument("--disable-notifications")
        browser_driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        browser_driver = webdriver.Firefox(options=options)
        browser_driver.set_window_size(1440, 1000)
    else:
        raise ValueError(f"Unsupported browser: {browser}. Use chrome or firefox.")

    browser_driver.implicitly_wait(0)
    browser_driver.set_page_load_timeout(30)
    yield browser_driver
    browser_driver.quit()
