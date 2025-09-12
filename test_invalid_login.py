from playwright.sync_api import sync_playwright
import pytest

class TestInvalidLogin:
    def setup_method(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    def teardown_method(self):
        self.context.close()
        self.browser.close()
        self.playwright.stop()

    def test_invalid_login(self):
        try:
            # Navigate to the login page
            self.page.goto("http://example.com/login")
            
            # Fill in the username
            self.page.fill("input[name='username']", "invalid_user")
            
            # Click the login button
            self.page.click("button[type='submit']")
            
            # Validate the error message
            if self.page.locator(".error-message").count() > 0:
                error_message = self.page.locator(".error-message").inner_text()
                assert error_message == "Invalid username or password."
            else:
                pytest.fail("Error message element not found.")
        
        except Exception as e:
            pytest.fail(f"Test failed due to an exception: {str(e)}")