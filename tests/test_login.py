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

def login(page, username, password):
    page.fill('input[name="username"]', username)
    page.fill('input[name="password"]', password)
    page.click('button[type="submit"]')

def test_title_validation(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    assert page.title() == "Expected Title"
    page.close()

def test_login_form_attributes(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    assert page.query_selector("input[name='username']").get_attribute("type") == "text"
    assert page.query_selector("input[name='password']").get_attribute("type") == "password"
    page.close()

def test_css_properties(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    assert page.query_selector("input[name='username']").evaluate("el => getComputedStyle(el).border") == "1px solid #ccc"
    page.close()

def test_valid_login(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    login(page, "valid_user", "valid_password")
    assert page.locator("text=Welcome").is_visible()
    page.close()

def test_invalid_login(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    login(page, "invalid_user", "invalid_password")
    error_message = page.locator(".error-message").inner_text()
    assert error_message == "Invalid credentials"
    page.close()