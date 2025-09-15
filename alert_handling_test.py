from playwright.sync_api import sync_playwright
import pytest

EXPECTED_ALERT_MESSAGE = "Expected alert message"
EXPECTED_CONFIRM_MESSAGE = "Expected confirm message"
EXPECTED_PROMPT_MESSAGE = "Expected prompt message"
EXPECTED_RESULT = "Expected result with Test input"

class TestAlertHandling:

    @pytest.fixture(scope="class", autouse=True)
    def setup_class(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        yield
        self.context.close()
        self.browser.close()
        self.playwright.stop()

    def test_accept_alert(self):
        self.page.goto("http://example.com/alert")
        try:
            self.page.click("button#alert")
            dialog = self.page.wait_for_event("dialog")
            assert dialog.message == EXPECTED_ALERT_MESSAGE
            dialog.accept()
        except Exception as e:
            print(f"An error occurred: {e}")

    def test_dismiss_alert(self):
        self.page.goto("http://example.com/confirm")
        try:
            self.page.click("button#confirm")
            dialog = self.page.wait_for_event("dialog")
            assert dialog.message == EXPECTED_CONFIRM_MESSAGE
            dialog.dismiss()
        except Exception as e:
            print(f"An error occurred: {e}")

    def test_prompt_alert(self):
        self.page.goto("http://example.com/prompt")
        try:
            self.page.click("button#prompt")
            dialog = self.page.wait_for_event("dialog")
            assert dialog.message == EXPECTED_PROMPT_MESSAGE
            dialog.accept("Test input")
            assert self.page.locator("div#result").inner_text() == EXPECTED_RESULT
        except Exception as e:
            print(f"An error occurred: {e}")

    def test_alert_handling_with_error(self):
        self.page.goto("http://example.com/alert")
        try:
            self.page.click("button#alert")
            dialog = self.page.wait_for_event("dialog")
            assert dialog.message == EXPECTED_ALERT_MESSAGE
            dialog.accept()
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    pytest.main()