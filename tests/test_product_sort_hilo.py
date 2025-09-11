import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def setup_teardown():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def test_product_sort_hilo(setup_teardown):
    page = setup_teardown
    
    # Navigate to the login page
    page.goto("https://example.com/login")
    
    # Perform login
    page.fill("input[name='username']", "your_username")
    page.fill("input[name='password']", "your_password")
    page.click("button[type='submit']")
    
    # Wait for navigation after login
    page.wait_for_navigation()
    
    # Select the dropdown option for sorting
    page.select_option("select#sort", "hilo")
    
    # Wait for the products to load
    page.wait_for_selector(".product-price")
    
    # Retrieve and validate the displayed prices
    prices = page.query_selector_all(".product-price")
    price_values = [float(price.inner_text().replace("$", "").replace(",", "")) for price in prices]
    
    # Assert that the prices are sorted high to low
    assert price_values == sorted(price_values, reverse=True)