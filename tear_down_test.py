from playwright.sync_api import sync_playwright

class TearDownTest:
    def setup_method(self):
        try:
            self.playwright = sync_playwright().start()
            self.browser = self.playwright.chromium.launch(headless=False)
            self.context = self.browser.new_context()
            self.page = self.context.new_page()
        except Exception as e:
            print(f"Error during setup: {e}")
            self.teardown_method()

    def test_case(self):
        try:
            self.page.goto("http://example.com")
            assert "Example Domain" in self.page.title(), "Page title does not match expected value."
            self.page.click("text=More information...")
            self.page.wait_for_timeout(2000)  # Wait for 2 seconds
        except Exception as e:
            print(f"An error occurred during the test: {e}")
            raise

    def teardown_method(self):
        try:
            self.page.close()
            self.context.close()
            self.browser.close()
            self.playwright.stop()
        except Exception as e:
            print(f"Error during teardown: {e}")

if __name__ == "__main__":
    test = TearDownTest()
    test.setup_method()
    try:
        test.test_case()
    finally:
        test.teardown_method()