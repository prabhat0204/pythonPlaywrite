import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_valid_login(browser):
    page = browser.new_page()
    page.goto("http://example.com/login")
    page.fill("input[name='username']", "valid_user")
    page.fill("input[name='password']", "valid_password")
    page.click("button[type='submit']")
    page.wait_for_url("http://example.com/dashboard")
    assert page.url == "http://example.com/dashboard"
    page.close()

def test_invalid_login(browser):
    page = browser.new_page()
    page.goto("http://example.com/login")
    page.fill("input[name='username']", "invalid_user")
    page.fill("input[name='password']", "invalid_password")
    page.click("button[type='submit']")
    page.wait_for_selector(".error-message")
    assert page.locator(".error-message").is_visible()
    page.close()

def test_empty_username(browser):
    page = browser.new_page()
    page.goto("http://example.com/login")
    page.fill("input[name='password']", "some_password")
    page.click("button[type='submit']")
    page.wait_for_selector(".error-message")
    assert page.locator(".error-message").is_visible()
    page.close()

def test_empty_password(browser):
    page = browser.new_page()
    page.goto("http://example.com/login")
    page.fill("input[name='username']", "some_user")
    page.click("button[type='submit']")
    page.wait_for_selector(".error-message")
    assert page.locator(".error-message").is_visible()
    page.close()

def test_alert_handling(browser):
    page = browser.new_page()
    page.goto("http://example.com/login")
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("button[type='alert']")
    page.close()

def test_dropdown_selection(browser):
    page = browser.new_page()
    page.goto("http://example.com/login")
    page.select_option("select[name='role']", "admin")
    page.fill("input[name='username']", "admin_user")
    page.fill("input[name='password']", "admin_password")
    page.click("button[type='submit']")
    page.wait_for_url("http://example.com/dashboard")
    assert page.url == "http://example.com/dashboard"
    page.close()

def test_multiple_windows(browser):
    page = browser.new_page()
    page.goto("http://example.com/login")
    page.click("a[target='_blank']")
    page.wait_for_event("popup")
    new_page = page.context.pages[-1]
    new_page.wait_for_load_state("load")
    assert new_page.url == "http://example.com/another_page"
    new_page.close()
    page.close()