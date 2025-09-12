from playwright.sync_api import sync_playwright

def test_product_sort_hilo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the login page
        page.goto("https://example.com/login")

        # Perform login actions
        page.fill("input[name='username']", "your_username")
        page.fill("input[name='password']", "your_password")
        page.click("button[type='submit']")

        # Wait for navigation after login
        page.wait_for_navigation()

        # Navigate to the products page
        page.goto("https://example.com/products")

        # Select the sorting dropdown and choose 'Price: High to Low'
        page.select_option("select#sort", "price_high_to_low")

        # Wait for the products to be sorted
        page.wait_for_selector(".product-price", timeout=5000)  # Wait for prices to be visible

        # Get the prices of the products displayed
        prices = page.query_selector_all(".product-price")
        price_values = [float(price.inner_text().replace('$', '').replace(',', '')) for price in prices]

        # Verify that the prices are sorted from high to low
        assert price_values == sorted(price_values, reverse=True), "Products are not sorted from high to low"

        # Close the browser context
        context.close()
        browser.close()

test_product_sort_hilo()