from playwright.sync_api import sync_playwright
import pytest

class LoginPageTest:
    def setup_method(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.page.set_viewport_size({"width": 1280, "height": 720})
        self.page.goto("https://www.swaglabs.com")

    def teardown_method(self):
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        self.playwright.stop()

    def test_title(self):
        expected_title = "Swag Labs"
        actual_title = self.page.title()
        assert actual_title == expected_title, f"Expected title '{expected_title}', but got '{actual_title}'"

    def test_login_form_attributes(self):
        username_input = self.page.query_selector("input[data-test='username']")
        password_input = self.page.query_selector("input[data-test='password']")
        login_button = self.page.query_selector("input[data-test='login-button']")

        assert username_input.is_visible(), "Username input is not visible"
        assert password_input.is_visible(), "Password input is not visible"
        assert login_button.is_visible(), "Login button is not visible"

    def test_login_button_css_attributes(self):
        login_button = self.page.query_selector("input[data-test='login-button']")
        expected_css = {
            "background-color": "rgba(255, 0, 0, 1)",
            "color": "rgba(255, 255, 255, 1)"
        }
        for property, expected_value in expected_css.items():
            actual_value = login_button.evaluate(f"el => getComputedStyle(el).getPropertyValue('{property}')")
            assert actual_value == expected_value, f"Expected {property} '{expected_value}', but got '{actual_value}'"

    def test_valid_login(self):
        self.page.fill("input[data-test='username']", "standard_user")
        self.page.fill("input[data-test='password']", "secret_sauce")
        self.page.click("input[data-test='login-button']")
        self.page.wait_for_navigation()
        assert self.page.url == "https://www.swaglabs.com/inventory.html", "Login failed, URL did not match"

    def test_invalid_login(self):
        self.page.fill("input[data-test='username']", "invalid_user")
        self.page.fill("input[data-test='password']", "wrong_password")
        self.page.click("input[data-test='login-button']")
        error_message = self.page.wait_for_selector("h3[data-test='error']", timeout=5000)
        assert error_message.is_visible(), "Error message not displayed for invalid login"
        assert error_message.inner_text() == "Epic sadface: Username and password do not match any user in this service", "Error message text does not match"