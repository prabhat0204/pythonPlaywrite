from playwright.sync_api import sync_playwright

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the product page
        page.goto("https://example.com/products")

        # Select 'lohi' from the product sort dropdown
        page.select_option("select#product_sort", "lohi")

        # Wait for the products to be sorted
        page.wait_for_timeout(2000)  # Adjust timeout as necessary

        # Retrieve and sort prices
        prices = page.query_selector_all(".product-price")
        sorted_prices = sorted(float(price.inner_text().replace('$', '').replace(',', '')) for price in prices)

        # Verify that the prices are sorted low to high
        displayed_prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in prices]
        assert displayed_prices == sorted_prices, "Prices are not sorted correctly"

        # Close the browser
        context.close()
        browser.close()

if __name__ == "__main__":
    run_test()