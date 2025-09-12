import asyncio
from playwright.sync_api import sync_playwright

def test_product_sort_hilo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://example.com/products")  # Replace with the actual URL

        # Click on the dropdown to sort products
        page.click("select#sort-dropdown")  # Replace with the actual selector for the dropdown
        page.select_option("select#sort-dropdown", "price-desc")  # Replace with the actual value for high to low

        # Wait for the products to be sorted
        page.wait_for_timeout(1000)  # Adjust timeout as necessary

        # Retrieve product prices
        prices = page.locator(".product-price").all_text_contents()  # Replace with the actual selector for product prices
        prices = [float(price.replace("$", "").replace(",", "").strip()) for price in prices]

        # Verify that prices are sorted from high to low
        assert prices == sorted(prices, reverse=True), "Prices are not sorted from high to low"

        # Teardown
        context.close()
        browser.close()

if __name__ == "__main__":
    test_product_sort_hilo()