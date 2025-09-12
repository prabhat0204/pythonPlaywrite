import pytest
from playwright.sync_api import sync_playwright

class LoginTest:
    def setup_method(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()
        self.page = self.browser.new_page()
        self.page.goto("http://example.com/login")

    def teardown_method(self):
        self.browser.close()
        self.playwright.stop()

    def test_title_verification(self):
        assert self.page.title() == "Login Page"

    def test_form_placeholder(self):
        username_placeholder = self.page.query_selector("input[name='username']")
        assert username_placeholder.get_attribute("placeholder") == "Enter your username"

    def test_css_properties(self):
        login_button = self.page.query_selector("button[type='submit']")
        assert login_button.evaluate("element => getComputedStyle(element).backgroundColor") == "rgb(0, 123, 255)"

    def test_valid_login(self):
        self.page.fill("input[name='username']", "valid_user")
        self.page.fill("input[name='password']", "valid_password")
        self.page.click("button[type='submit']")
        assert self.page.url == "http://example.com/dashboard"

    def test_invalid_login(self):
        self.page.fill("input[name='username']", "invalid_user")
        self.page.fill("input[name='password']", "invalid_password")
        self.page.click("button[type='submit']")
        error_message = self.page.query_selector(".error")
        assert error_message.inner_text() == "Invalid username or password"

def test_login():
    login_test = LoginTest()
    login_test.setup_method()
    try:
        login_test.test_title_verification()
        login_test.test_form_placeholder()
        login_test.test_css_properties()
        login_test.test_valid_login()
        login_test.test_invalid_login()
    finally:
        login_test.teardown_method()