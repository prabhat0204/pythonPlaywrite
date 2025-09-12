from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # Test Case 1: Verify Sorting from Z to A
        page.goto('http://example.com')
        page.select_option('select#sort-dropdown', 'Z to A')
        page.wait_for_selector('select#sort-dropdown', timeout=5000)  # Wait for dropdown to be available
        selected_value = page.locator('select#sort-dropdown').input_value()
        assert selected_value == 'Z to A', "Dropdown did not select 'Z to A'"

        # Test Case 2: Verify Sorting from High to Low Price
        page.goto('http://example.com')
        page.select_option('select#sort-dropdown', 'High to Low')
        page.wait_for_selector('.product-price', timeout=5000)  # Wait for product prices to be available
        prices = page.locator('.product-price').all_text_contents()
        prices = [float(price.replace('$', '').replace(',', '')) for price in prices]  # Convert prices to float
        assert prices == sorted(prices, reverse=True), "Prices are not sorted from high to low"

        browser.close()

if __name__ == "__main__":
    run_tests()