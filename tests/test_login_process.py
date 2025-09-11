import pytest
from playwright.sync_api import sync_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")
        self.error_message = page.locator(".error-message")

    def enter_username(self, username):
        self.username_input.fill(username)

    def enter_password(self, password):
        self.password_input.fill(password)

    def click_login(self):
        if self.login_button.is_visible():
            self.login_button.click()

    def get_error_message(self):
        return self.error_message.text_content()

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture(scope="module")
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

def test_login_process(page):
    page.goto("https://example.com/login")
    login_page = LoginPage(page)

    login_page.enter_username("testuser")
    login_page.enter_password("wrongpassword")
    login_page.click_login()

    error_message = login_page.get_error_message()
    assert error_message == "Invalid username or password."

def test_successful_login(page):
    page.goto("https://example.com/login")
    login_page = LoginPage(page)

    login_page.enter_username("validuser")
    login_page.enter_password("validpassword")
    login_page.click_login()

    # Assuming successful login redirects to a dashboard
    page.wait_for_url("https://example.com/dashboard")
    assert page.title() == "Dashboard"  # Adjust based on actual title after login