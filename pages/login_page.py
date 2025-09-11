from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_selector = 'input[name="username"]'
        self.password_selector = 'input[name="password"]'
        self.login_button_selector = 'button[type="submit"]'
        self.error_message_selector = '.error-message'
        self.dropdown_selector = 'select[name="options"]'  # Example dropdown selector

    def enter_username(self, username: str):
        self.page.wait_for_selector(self.username_selector)
        self.page.fill(self.username_selector, username)

    def enter_password(self, password: str):
        self.page.wait_for_selector(self.password_selector)
        self.page.fill(self.password_selector, password)

    def click_login_button(self):
        self.page.wait_for_selector(self.login_button_selector)
        self.page.click(self.login_button_selector)

    def get_error_message(self):
        self.page.wait_for_selector(self.error_message_selector)
        return self.page.text_content(self.error_message_selector)

    def get_login_button_css_attributes(self):
        self.page.wait_for_selector(self.login_button_selector)
        return self.page.evaluate(f"() => {{ return window.getComputedStyle(document.querySelector('{self.login_button_selector}')); }}")

    def select_dropdown_option(self, value: str):
        self.page.wait_for_selector(self.dropdown_selector)
        self.page.select_option(self.dropdown_selector, value)

    def handle_alert(self):
        self.page.on("dialog", lambda dialog: dialog.accept())  # Accepts any alert dialog


import pytest
from playwright.sync_api import sync_playwright
from utils.login_page import LoginPage

@pytest.fixture(scope="function")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def test_successful_login(browser):
    page = browser
    page.goto("https://example.com/login")
    login_page = LoginPage(page)

    login_page.enter_username("valid_user")
    login_page.enter_password("valid_password")
    login_page.click_login_button()

    assert page.url == "https://example.com/dashboard"

def test_failed_login(browser):
    page = browser
    page.goto("https://example.com/login")
    login_page = LoginPage(page)

    login_page.enter_username("invalid_user")
    login_page.enter_password("invalid_password")
    login_page.click_login_button()

    error_message = login_page.get_error_message()
    assert error_message == "Invalid username or password."

def test_login_button_css_attributes(browser):
    page = browser
    page.goto("https://example.com/login")
    login_page = LoginPage(page)

    css_attributes = login_page.get_login_button_css_attributes()
    assert css_attributes['display'] == 'block'  # Example assertion

def test_dropdown_selection(browser):
    page = browser
    page.goto("https://example.com/login")
    login_page = LoginPage(page)

    login_page.select_dropdown_option("option_value")  # Replace with actual option value

def test_alert_handling(browser):
    page = browser
    page.goto("https://example.com/login")
    login_page = LoginPage(page)

    login_page.handle_alert()  # This will accept any alert that appears during the test
    # Additional actions that may trigger an alert can be added here.