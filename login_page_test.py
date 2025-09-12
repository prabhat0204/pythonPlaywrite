import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_title_validation(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    assert page.title() == "Expected Title"
    page.close()

def test_login_form_attributes(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    login_form = page.query_selector("form#login")
    assert login_form is not None
    assert login_form.get_attribute("method") == "post"
    page.close()

def test_css_attributes_of_login_button(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    login_button = page.query_selector("button#login-button")
    css_property = login_button.evaluate("el => getComputedStyle(el).backgroundColor")
    assert css_property == "expectedColor"
    page.close()

def test_valid_login(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    page.fill("input#username", "validUser")
    page.fill("input#password", "validPassword")
    page.click("button#login-button")
    assert page.url == "https://example.com/dashboard"
    page.close()

def test_invalid_login(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")
    page.fill("input#username", "invalidUser")
    page.fill("input#password", "invalidPassword")
    page.click("button#login-button")
    error_message = page.query_selector("div.error")
    assert error_message is not None
    page.close()