from playwright.sync_api import sync_playwright

def run_product_sort_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Setup: Login and navigate to dashboard
            page.goto("https://example.com/login")
            page.fill("input[name='username']", "your_username")
            page.fill("input[name='password']", "your_password")
            page.click("button[type='submit']")
            page.wait_for_navigation()
            
            # Ensure we are on the dashboard
            assert page.url == "https://example.com/dashboard"

            # Test: Sort products from high to low price
            page.select_option("select#sort", "price_desc")
            page.wait_for_timeout(1000)  # Wait for products to be sorted

            # Extract displayed prices
            prices = page.query_selector_all(".product-price")
            price_values = [float(price.inner_text().replace('$', '').replace(',', '')) for price in prices]

            # Verify prices are sorted high to low
            assert len(price_values) > 0, "No prices found"
            assert price_values == sorted(price_values, reverse=True), "Prices are not sorted correctly"

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Teardown: Close context and browser
            context.close()
            browser.close()

if __name__ == "__main__":
    run_product_sort_test()