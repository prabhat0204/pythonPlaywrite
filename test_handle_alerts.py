from playwright.sync_api import sync_playwright

class TestHandleAlerts:
    def setup_method(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    def teardown_method(self):
        self.context.close()
        self.browser.close()
        self.playwright.stop()

    def test_handle_simple_alert(self):
        self.page.goto("http://example.com/alert")
        self.page.on("dialog", lambda dialog: dialog.accept())
        self.page.click("button#simple-alert")
        self.page.wait_for_selector("text=Alert was handled")
        assert self.page.locator("text=Alert was handled").is_visible()

    def test_handle_confirm_alert(self):
        self.page.goto("http://example.com/confirm")
        self.page.on("dialog", lambda dialog: dialog.accept())
        self.page.click("button#confirm-alert")
        self.page.wait_for_selector("text=Confirm was accepted")
        assert self.page.locator("text=Confirm was accepted").is_visible()

    def test_handle_prompt_alert(self):
        self.page.goto("http://example.com/prompt")
        self.page.on("dialog", lambda dialog: dialog.accept("Test input"))
        self.page.click("button#prompt-alert")
        self.page.wait_for_selector("text=Prompt was accepted with input: Test input")
        assert self.page.locator("text=Prompt was accepted with input: Test input").is_visible()

    def test_handle_alert_with_cancel(self):
        self.page.goto("http://example.com/confirm")
        self.page.on("dialog", lambda dialog: dialog.dismiss())
        self.page.click("button#confirm-alert")
        self.page.wait_for_selector("text=Confirm was dismissed")
        assert self.page.locator("text=Confirm was dismissed").is_visible()

if __name__ == "__main__":
    test = TestHandleAlerts()
    test.setup_method()
    try:
        test.test_handle_simple_alert()
        test.test_handle_confirm_alert()
        test.test_handle_prompt_alert()
        test.test_handle_alert_with_cancel()
    finally:
        test.teardown_method()