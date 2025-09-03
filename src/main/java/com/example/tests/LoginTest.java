from playwright.sync_api import sync_playwright
import pytest

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_selector = "input[name='username']"
        self.password_selector = "input[name='password']"
        self.login_button_selector = "button[type='submit']"
        self.success_message_selector = "text='Welcome'"

    def fill_username(self, username):
        self.page.fill(self.username_selector, username)

    def fill_password(self, password):
        self.page.fill(self.password_selector, password)

    def submit(self):
        self.page.click(self.login_button_selector)

class LoginTest:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.page.goto("http://example.com/login")

    def test_valid_login(self):
        login_page = LoginPage(self.page)
        login_page.fill_username("your_username")
        login_page.fill_password("your_password")
        login_page.submit()
        assert self.page.url == "http://example.com/dashboard"
        assert self.page.is_visible(login_page.success_message_selector)

    @pytest.fixture(autouse=True)
    def teardown(self):
        self.page.close()
        self.context.close()
        self.browser.close()
        self.playwright.stop()