from playwright.sync_api import sync_playwright

class TearDownTest:
    def setup_method(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    def test_alert_handling(self):
        try:
            self.page.goto("http://example.com")
            self.page.click("button#alert")  # Assuming there's a button that triggers an alert
            self.page.wait_for_timeout(1000)  # Wait for the alert to appear
            self.page.on("dialog", lambda dialog: dialog.accept())  # Handle the alert
        except Exception as e:
            print(f"An error occurred: {e}")

    def tear_down_method(self):
        try:
            self.context.close()
            self.browser.close()
            self.playwright.stop()
        except Exception as e:
            print(f"An error occurred during teardown: {e}")

if __name__ == "__main__":
    test = TearDownTest()
    test.setup_method()
    test.test_alert_handling()
    test.tear_down_method()