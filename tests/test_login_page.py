import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

def test_login_success(browser):
    page = browser.new_page()
    page.goto("http://example.com/login")
    page.fill("#username", "valid_user")
    page.fill("#password", "valid_password")
    page.click("#login-button")
    assert page.url == "http://example.com/dashboard"
    page.close()

def test_login_failure(browser):
    page = browser.new_page()
    page.goto("http://example.com/login")
    page.fill("#username", "invalid_user")
    page.fill("#password", "invalid_password")
    page.click("#login-button")
    assert page.locator("#error-message").is_visible()
    page.close()

def test_alert_handling(browser):
    page = browser.new_page()
    page.goto("http://example.com/alert")
    page.click("#trigger-alert")
    page.on("dialog", lambda dialog: dialog.accept())
    assert page.locator("#alert-handled").is_visible()
    page.close()

def test_dropdown_selection(browser):
    page = browser.new_page()
    page.goto("http://example.com/dropdown")
    page.select_option("#dropdown", "option_value")
    assert page.locator("#selected-option").inner_text() == "Expected Option"
    page.close()

def test_multiple_windows(browser):
    page = browser.new_page()
    page.goto("http://example.com")
    page.click("#open-new-window")
    new_page = page.context.pages[-1]
    new_page.bring_to_front()
    assert new_page.url == "http://example.com/new-window"
    new_page.close()
    page.close()

def test_hover_action(browser):
    page = browser.new_page()
    page.goto("http://example.com/hover")
    page.hover("#hover-element")
    assert page.locator("#hover-result").is_visible()
    page.close()

def test_drag_and_drop(browser):
    page = browser.new_page()
    page.goto("http://example.com/drag-and-drop")
    source = page.locator("#drag-source")
    target = page.locator("#drop-target")
    source.drag_and_drop(target)
    assert target.inner_text() == "Dropped!"
    page.close()