import pytest
from playwright.sync_api import Page, expect
from utils.login_page import LoginPage

@pytest.fixture(scope="module")
def setup_browser_context(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

def test_page_title(setup_browser_context):
    page = setup_browser_context
    page.goto("https://example.com/login")
    expect(page).to_have_title("Login Page Title")

def test_login_form_attributes(setup_browser_context):
    page = setup_browser_context
    login_page = LoginPage(page)
    login_page.navigate()
    expect(login_page.username_input).to_have_attribute("placeholder", "Enter username")
    expect(login_page.password_input).to_have_attribute("placeholder", "Enter password")
    expect(login_page.login_button).to_be_visible()

def test_css_properties(setup_browser_context):
    page = setup_browser_context
    login_page = LoginPage(page)
    login_page.navigate()
    expect(login_page.login_button).to_have_css("background-color", "rgb(0, 123, 255)")

def test_valid_login(setup_browser_context):
    page = setup_browser_context
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("valid_username", "valid_password")
    expect(page).to_have_url("https://example.com/dashboard")

def test_invalid_login(setup_browser_context):
    page = setup_browser_context
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("invalid_username", "invalid_password")
    expect(page.locator("text=Invalid credentials")).to_be_visible()