from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_locator = "input[name='username']"
        self.password_locator = "input[name='password']"
        self.login_button_locator = "button[type='submit']"
        self.error_message_locator = ".error-message"
        self.alert_locator = ".alert"
        self.dropdown_locator = "select[name='options']"

    def fill_username(self, username: str):
        self.page.fill(self.username_locator, username)

    def fill_password(self, password: str):
        self.page.fill(self.password_locator, password)

    def click_login(self):
        self.page.click(self.login_button_locator)

    def get_error_message(self):
        return self.page.text_content(self.error_message_locator)

    def get_page_title(self):
        return self.page.title()

    def check_username_placeholder(self):
        return self.page.get_attribute(self.username_locator, "placeholder")

    def check_login_button_css(self):
        return self.page.evaluate("element => getComputedStyle(element)", self.page.query_selector(self.login_button_locator))

    def is_error_visible(self):
        return self.page.is_visible(self.error_message_locator)

    def handle_alert(self):
        self.page.on("dialog", lambda dialog: dialog.accept())
        if self.page.is_visible(self.alert_locator):
            return self.page.text_content(self.alert_locator)
        return None

    def select_from_dropdown(self, value: str):
        self.page.select_option(self.dropdown_locator, value)

    def wait_for_error_message(self):
        self.page.wait_for_selector(self.error_message_locator, state='visible')


import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

@pytest.fixture(scope="function")
def setup():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        yield page
        browser.close()

def test_login_with_valid_credentials(setup):
    page = setup
    login_page = LoginPage(page)
    page.goto("https://example.com/login")
    login_page.fill_username("valid_user")
    login_page.fill_password("valid_password")
    login_page.click_login()
    assert page.title() == "Dashboard"

def test_login_with_invalid_credentials(setup):
    page = setup
    login_page = LoginPage(page)
    page.goto("https://example.com/login")
    login_page.fill_username("invalid_user")
    login_page.fill_password("invalid_password")
    login_page.click_login()
    login_page.wait_for_error_message()
    assert login_page.get_error_message() == "Invalid credentials"
    assert login_page.is_error_visible()

def test_alert_handling(setup):
    page = setup
    login_page = LoginPage(page)
    page.goto("https://example.com/login")
    page.click("button.trigger-alert")
    alert_message = login_page.handle_alert()
    assert alert_message is not None

def test_dropdown_selection(setup):
    page = setup
    login_page = LoginPage(page)
    page.goto("https://example.com/login")
    login_page.select_from_dropdown("option1")
    # Add assertions to verify the selection if necessary