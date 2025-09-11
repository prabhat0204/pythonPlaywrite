import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def login(page, username, password):
    page.goto("https://example.com/login")
    page.fill("input[name='username']", username)
    page.fill("input[name='password']", password)
    page.click("button[type='submit']")

def test_successful_login(browser_context):
    page = browser_context
    login(page, "valid_user", "valid_password")
    assert page.is_visible("selector_for_dashboard_element")

def test_unsuccessful_login(browser_context):
    page = browser_context
    login(page, "invalid_user", "invalid_password")
    assert page.is_visible("selector_for_error_message")