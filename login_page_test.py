import pytest
from playwright.sync_api import sync_playwright

class LoginPageTest:

    @pytest.fixture(scope="class", autouse=True)
    def setup(self):
        with sync_playwright() as p:
            self.browser = p.chromium.launch(headless=False)
            self.context = self.browser.new_context()
            self.page = self.context.new_page()
            self.page.goto("https://example.com/login")
            yield
            self.teardown()

    def teardown(self):
        if self.browser:
            try:
                self.browser.close()
            except Exception as e:
                print(f"Error closing browser: {e}")

    def test_title(self):
        assert self.page.title() == "Swag Labs"

    def test_login_form_attributes(self):
        assert self.page.query_selector("input[name='username']") is not None
        assert self.page.query_selector("input[name='password']") is not None
        assert self.page.query_selector("button[type='submit']").is_visible()

    def test_login_button_css_attributes(self):
        login_button = self.page.query_selector("button[type='submit']")
        css_properties = login_button.evaluate("element => getComputedStyle(element)")
        assert css_properties['backgroundColor'] == "expected_color"

    def test_valid_login(self):
        self.page.fill("input[name='username']", "valid_user")
        self.page.fill("input[name='password']", "valid_password")
        self.page.click("button[type='submit']")
        assert self.page.url == "https://example.com/dashboard"

    def test_invalid_login(self):
        self.page.fill("input[name='username']", "invalid_user")
        self.page.fill("input[name='password']", "invalid_password")
        self.page.click("button[type='submit']")
        error_message = self.page.query_selector(".error-message")
        assert error_message.is_visible()
        assert error_message.inner_text() == "Invalid credentials"