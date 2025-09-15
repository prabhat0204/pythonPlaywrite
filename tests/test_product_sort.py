from playwright.sync_api import sync_playwright

def test_product_sort_hilo(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    try:
        # Setup: Navigate to the target URL and perform login
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "your_username")
        page.fill("input[name='password']", "your_password")
        page.click("button[type='submit']")
        page.wait_for_navigation()

        # Test: Verify product sorting functionality
        page.goto("https://example.com/products")
        page.select_option("select#sort", "price_desc")  # Assuming the dropdown has an id of 'sort'
        page.wait_for_timeout(2000)  # Wait for products to be sorted

        # Collect prices and verify sorting
        prices = page.query_selector_all(".product-price")  # Assuming product prices have a class of 'product-price'
        price_values = [float(price.inner_text().replace('$', '').replace(',', '')) for price in prices]
        
        assert price_values == sorted(price_values, reverse=True), "Prices are not sorted correctly"

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Teardown: Close the browser
        context.close()
        browser.close()

with sync_playwright() as playwright:
    test_product_sort_hilo(playwright)