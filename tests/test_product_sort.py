import pytest
from playwright.sync_api import sync_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page

    def login(self, username, password):
        self.page.fill('input[name="username"]', username)
        self.page.fill('input[name="password"]', password)
        self.page.click('button[type="submit"]')

@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_product_sort_hilo(browser_context):
    page = browser_context.new_page()

    try:
        # Navigate to the login page
        page.goto('https://example.com/login')

        # Instantiate LoginPage and perform login
        login_page = LoginPage(page)
        login_page.login('testuser', 'testpassword')

        # Navigate to the products page
        page.goto('https://example.com/products')

        # Select the dropdown for sorting products from high to low
        page.select_option('select#sort', 'price_desc')

        # Wait for the products to be sorted
        page.wait_for_selector('.product-price')

        # Retrieve product prices and verify sorting
        prices = page.query_selector_all('.product-price')
        price_values = [float(price.inner_text().replace('$', '').replace(',', '')) for price in prices]

        assert price_values == sorted(price_values, reverse=True), "Products are not sorted from high to low"
    except Exception as e:
        pytest.fail(f"Test failed due to an exception: {e}")
    finally:
        page.close()