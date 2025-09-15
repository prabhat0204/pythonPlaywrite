from playwright.sync_api import sync_playwright

class TestDropdownFunctionality:
    def setup_method(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.page.goto("http://example.com/login")  # Replace with actual URL
        self.page.fill("input[name='username']", "your_username")  # Replace with actual username
        self.page.fill("input[name='password']", "your_password")  # Replace with actual password
        self.page.click("button[type='submit']")  # Replace with actual login button selector

    def teardown_method(self):
        self.browser.close()
        self.playwright.stop()

    def test_multiple_selection(self):
        # Test for multiple selection in dropdown
        self.page.goto("http://example.com/dropdown")  # Replace with actual URL
        dropdown = self.page.locator("select#main-dropdown")  # Replace with actual dropdown selector
        dropdown.select_option(["option1", "option2"])  # Replace with actual options
        selected_options = dropdown.evaluate("select => Array.from(select.selectedOptions).map(option => option.value)")
        assert "option1" in selected_options
        assert "option2" in selected_options

    def test_product_sort_liho(self):
        # Test for product sorting functionality
        self.page.goto("http://example.com/products")  # Replace with actual URL
        dropdown = self.page.locator("select#sort-dropdown")  # Replace with actual dropdown selector
        dropdown.select_option("lohi")  # Replace with actual option for low to high sorting
        # Add assertions to verify that products are sorted correctly
        prices = self.page.locator(".product-price").all_text_contents()  # Replace with actual price selector
        assert prices == sorted(prices, key=lambda x: float(x.replace('$', '').strip()))  # Adjust sorting logic as needed

if __name__ == "__main__":
    test = TestDropdownFunctionality()
    test.setup_method()
    try:
        test.test_multiple_selection()
        test.test_product_sort_liho()
    finally:
        test.teardown_method()