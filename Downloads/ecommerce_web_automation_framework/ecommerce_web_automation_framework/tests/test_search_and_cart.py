from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.home_page import HomePage
from pages.search_page import SearchPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_search_returns_matching_products(driver, config):
    home = HomePage(driver, config["timeout"]).load(config["base_url"])
    home.search("computer")

    results = SearchPage(driver, config["timeout"])
    assert results.title().lower() == "search"
    assert results.products(), "Expected at least one product for search term 'computer'."


def test_add_product_to_cart_and_validate_cart(driver, config):
    home = HomePage(driver, config["timeout"]).load(config["base_url"])
    home.search("computer")

    # Open the first product returned by the search.
    first_product_link = (By.CSS_SELECTOR, ".product-item .product-title a")
    home.click(first_product_link)

    product = ProductPage(driver, config["timeout"])
    expected_product_name = product.title()
    product.add_to_cart()

    # Wait for the cart notification and dismiss it if the close control is available.
    product.wait.until(EC.visibility_of_element_located(ProductPage.SUCCESS_NOTIFICATION))
    close_notification = driver.find_elements(By.CSS_SELECTOR, "#bar-notification .close")
    if close_notification:
        close_notification[0].click()

    home.go_to_cart()
    cart = CartPage(driver, config["timeout"])
    actual_names = cart.item_names()

    assert any(expected_product_name in name or name in expected_product_name for name in actual_names), (
        f"Expected '{expected_product_name}' in cart, got: {actual_names}"
    )
