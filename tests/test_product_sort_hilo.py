import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_product_sort_hilo(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/products")

    # Sort products high to low
    page.select_option("select#sort", "price_desc")

    # Wait for products to be sorted
    page.wait_for_selector(".product")

    # Verify the products are sorted correctly
    products = page.query_selector_all(".product .price")
    prices = [float(product.inner_text().replace("$", "")) for product in products]
    
    assert prices == sorted(prices, reverse=True)

    page.close()