import pytest
from playwright.sync_api import sync_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")
        self.error_message = page.locator(".error-message")

    def fill_username(self, username):
        self.username_input.fill(username)

    def fill_password(self, password):
        self.password_input.fill(password)

    def click_login(self):
        self.login_button.click()

    def get_error_message(self):
        return self.error_message.text_content()

@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_successful_login(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    login_page = LoginPage(page)

    login_page.fill_username("valid_user")
    login_page.fill_password("valid_password")
    login_page.click_login()

    page.wait_for_url("https://example.com/dashboard")
    assert page.url == "https://example.com/dashboard"
    page.close()

def test_unsuccessful_login(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    login_page = LoginPage(page)

    login_page.fill_username("invalid_user")
    login_page.fill_password("invalid_password")
    login_page.click_login()

    page.wait_for_selector(".error-message", timeout=5000)
    assert login_page.get_error_message() in ["Invalid username or password.", "Username or password is incorrect."]
    page.close()