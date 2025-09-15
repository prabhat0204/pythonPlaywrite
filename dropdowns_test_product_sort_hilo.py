from playwright.sync_api import sync_playwright

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the product page
        page.goto("http://example.com/products")

        # Select 'hilo' from the product sort dropdown
        page.select_option("select#product_sort", "hilo")

        # Wait for the products to be sorted
        page.wait_for_timeout(2000)  # Adjust timeout as necessary

        # Retrieve and sort prices
        prices = page.query_selector_all(".product-price")
        sorted_prices = sorted(float(price.inner_text().replace('$', '').replace(',', '')) for price in prices)

        # Verify the prices are sorted high to low
        displayed_prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in prices]
        assert displayed_prices == sorted_prices, "Prices are not sorted correctly"

        # Close the browser
        context.close()
        browser.close()

if __name__ == "__main__":
    run_test()