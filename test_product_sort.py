from playwright.sync_api import sync_playwright

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Setup: Navigate to the login page and perform login
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "your_username")
        page.fill("input[name='password']", "your_password")
        page.click("button[type='submit']")
        
        # Navigate to the product page
        page.goto("https://example.com/products")
        
        # Test: Select sorting option and validate prices
        page.select_option("select#sort", "price_high_to_low")
        
        # Wait for the products to be sorted
        page.wait_for_timeout(2000)  # Adjust timeout as necessary
        
        # Retrieve prices and validate sorting
        prices = page.query_selector_all(".product-price")
        price_values = [float(price.inner_text().replace("$", "").replace(",", "")) for price in prices]
        
        # Check if the prices are sorted in descending order
        assert price_values == sorted(price_values, reverse=True), "Prices are not sorted correctly"
        
        # Teardown: Close the browser
        context.close()
        browser.close()

if __name__ == "__main__":
    run_test()