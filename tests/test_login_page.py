import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_title_validation(browser_context):
    page = browser_context.new_page()
    page.goto("http://example.com/login")
    assert page.title() == "Expected Title"
    page.close()

def test_form_attributes(browser_context):
    page = browser_context.new_page()
    page.goto("http://example.com/login")
    username_input = page.locator("input[name='username']")
    password_input = page.locator("input[name='password']")
    assert username_input.get_attribute("placeholder") == "Enter username"
    assert password_input.get_attribute("placeholder") == "Enter password"
    page.close()

def test_css_properties(browser_context):
    page = browser_context.new_page()
    page.goto("http://example.com/login")
    login_button = page.locator("button[type='submit']")
    assert login_button.evaluate("el => getComputedStyle(el).backgroundColor") == "rgb(0, 123, 255)"  # Example CSS property
    page.close()

def test_valid_login(browser_context):
    page = browser_context.new_page()
    page.goto("http://example.com/login")
    page.fill("input[name='username']", "validUser")
    page.fill("input[name='password']", "validPassword")
    page.click("button[type='submit']")
    page.wait_for_url("http://example.com/dashboard")  # Wait for the URL to change
    assert page.url == "http://example.com/dashboard"  # Expected URL after successful login
    page.close()

def test_invalid_login(browser_context):
    page = browser_context.new_page()
    page.goto("http://example.com/login")
    page.fill("input[name='username']", "invalidUser")
    page.fill("input[name='password']", "invalidPassword")
    page.click("button[type='submit']")
    error_message = page.locator(".error-message")
    page.wait_for_selector(".error-message")  # Wait for the error message to be visible
    assert error_message.is_visible()  # Validate that the error message is displayed
    page.close()