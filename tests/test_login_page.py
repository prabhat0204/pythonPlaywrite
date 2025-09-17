import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

def test_successful_login(page):
    page.goto("http://example.com/login")
    page.fill("#username", "valid_user")
    page.fill("#password", "valid_password")
    page.click("#login-button")
    assert page.url == "http://example.com/dashboard"

def test_invalid_login(page):
    page.goto("http://example.com/login")
    page.fill("#username", "invalid_user")
    page.fill("#password", "invalid_password")
    page.click("#login-button")
    assert page.is_visible("#error-message")

def test_alert_handling(page):
    page.goto("http://example.com/login")
    page.click("#trigger-alert")
    page.on("dialog", lambda dialog: dialog.accept())
    assert page.is_visible("#alert-handled-message")

def test_dropdown_selection(page):
    page.goto("http://example.com/login")
    page.select_option("#dropdown", "option_value")
    assert page.evaluate("() => document.querySelector('#dropdown').value") == "option_value"