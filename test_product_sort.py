from playwright.sync_api import sync_playwright

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Setup: Navigate to the login page and perform login
        page.goto("http://example.com/login")
        page.fill("input[name='username']", "your_username")
        page.fill("input[name='password']", "your_password")
        page.click("button[type='submit']")
        page.wait_for_navigation()
        
        # Test: Sort products from high to low price
        page.goto("http://example.com/products")
        page.select_option("select#sort", "hilo")  # Select 'Price (high to low)'
        page.wait_for_timeout(1000)  # Wait for sorting to complete
        
        prices_hilo = page.query_selector_all(".product-price")
        price_values_hilo = [float(price.inner_text().replace("$", "").replace(",", "")) for price in prices_hilo]
        assert price_values_hilo == sorted(price_values_hilo, reverse=True), "Prices are not sorted correctly (high to low)"
        
        # Test: Sort products from low to high price
        page.select_option("select#sort", "lohi")  # Select 'Price (low to high)'
        page.wait_for_timeout(1000)  # Wait for sorting to complete
        
        prices_lohi = page.query_selector_all(".product-price")
        price_values_lohi = [float(price.inner_text().replace("$", "").replace(",", "")) for price in prices_lohi]
        assert price_values_lohi == sorted(price_values_lohi), "Prices are not sorted correctly (low to high)"
        
        # Teardown: Close the browser
        context.close()
        browser.close()

if __name__ == "__main__":
    run_test()