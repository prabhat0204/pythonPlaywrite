import pytest
from playwright.sync_api import sync_playwright
from utils.login_page import LoginPage

@pytest.fixture(scope="function")
def setup_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def test_title_validation(setup_browser):
    page = setup_browser
    page.goto("https://example.com/login")
    assert page.title() == "Expected Title"

def test_login_form_attributes(setup_browser):
    page = setup_browser
    page.goto("https://example.com/login")
    assert page.query_selector("input[name='username']") is not None
    assert page.query_selector("input[name='password']") is not None

def test_css_checks(setup_browser):
    page = setup_browser
    page.goto("https://example.com/login")
    assert page.query_selector("form").evaluate("el => getComputedStyle(el).display") == "block"

def test_valid_login(setup_browser):
    page = setup_browser
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "valid_user")
    page.fill("input[name='password']", "valid_password")
    page.click("button[type='submit']")
    page.wait_for_navigation()
    assert page.url == "https://example.com/dashboard"

def test_invalid_login(setup_browser):
    page = setup_browser
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "invalid_user")
    page.fill("input[name='password']", "invalid_password")
    page.click("button[type='submit']")
    assert page.is_visible("text=Invalid credentials")

def test_alert_handling(setup_browser):
    page = setup_browser
    page.goto("https://example.com/login")
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("button#trigger-alert")

def test_dropdown_interaction(setup_browser):
    page = setup_browser
    page.goto("https://example.com/login")
    page.select_option("select#dropdown", "option_value")

def test_multiple_windows(setup_browser):
    page = setup_browser
    page.goto("https://example.com/login")
    page.click("a#open-new-tab")
    new_page = page.context.wait_for_event("page")
    new_page.wait_for_load_state("load")
    assert new_page.url == "https://example.com/new-tab"

def test_explicit_wait(setup_browser):
    page = setup_browser
    page.goto("https://example.com/login")
    page.fill("input[name='username']", "valid_user")
    page.fill("input[name='password']", "valid_password")
    page.click("button[type='submit']")
    page.wait_for_selector("text=Welcome", timeout=5000)
    assert page.is_visible("text=Welcome")