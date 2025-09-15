from playwright.sync_api import sync_playwright

class AlertsManagementTest:
    def setup_method(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    def teardown_method(self):
        self.page.close()
        self.context.close()
        self.browser.close()
        self.playwright.stop()

    def test_accept_alert(self):
        try:
            self.page.goto("http://example.com/alert")
            self.page.click("button#alertButton")
            self.page.wait_for_timeout(1000)  # Wait for alert to appear
            self.page.on("dialog", lambda dialog: dialog.accept())
        except Exception as e:
            print(f"Error accepting alert: {e}")

    def test_dismiss_alert(self):
        try:
            self.page.goto("http://example.com/confirm")
            self.page.click("button#confirmButton")
            self.page.wait_for_timeout(1000)  # Wait for confirm dialog to appear
            self.page.on("dialog", lambda dialog: dialog.dismiss())
        except Exception as e:
            print(f"Error dismissing alert: {e}")

    def test_get_alert_text(self):
        try:
            self.page.goto("http://example.com/alert")
            self.page.click("button#alertButton")
            self.page.wait_for_timeout(1000)  # Wait for alert to appear
            alert_text = ""
            self.page.on("dialog", lambda dialog: alert_text := dialog.message())
            self.page.on("dialog", lambda dialog: dialog.accept())
            print(f"Alert text: {alert_text}")
        except Exception as e:
            print(f"Error retrieving alert text: {e}")

    def test_send_input_to_prompt(self):
        try:
            self.page.goto("http://example.com/prompt")
            self.page.click("button#promptButton")
            self.page.wait_for_timeout(1000)  # Wait for prompt dialog to appear
            self.page.on("dialog", lambda dialog: dialog.accept("Test input"))
        except Exception as e:
            print(f"Error sending input to prompt: {e}")

if __name__ == "__main__":
    test = AlertsManagementTest()
    test.setup_method()
    try:
        test.test_accept_alert()
        test.test_dismiss_alert()
        test.test_get_alert_text()
        test.test_send_input_to_prompt()
    finally:
        test.teardown_method()