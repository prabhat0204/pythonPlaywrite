import pytest
from playwright.sync_api import sync_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_selector = "input[name='username']"
        self.password_selector = "input[name='password']"
        self.login_button_selector = "button[type='submit']"
        self.success_message_selector = "selector-for-success-message"

    def fill_username(self, username):
        self.page.fill(self.username_selector, username)

    def fill_password(self, password):
        self.page.fill(self.password_selector, password)

    def submit(self):
        self.page.click(self.login_button_selector)

class LoginTest:
    @pytest.fixture(autouse=True)
    def setup(self):
        with sync_playwright() as p:
            self.browser = p.chromium.launch()
            self.page = self.browser.new_page()
            self.page.goto("https://example.com/login")

    def test_login(self):
        login_page = LoginPage(self.page)
        login_page.fill_username("testuser")
        login_page.fill_password("password")
        login_page.submit()
        assert self.page.locator(login_page.success_message_selector).is_visible()

    @pytest.fixture(autouse=True)
    def teardown(self):
        self.browser.close()