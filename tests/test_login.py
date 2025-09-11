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

@pytest.fixture()
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()

def test_successful_login(page):
    try:
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")
        assert page.url == "https://example.com/dashboard"
    except Exception as e:
        pytest.fail(f"Test failed due to: {e}")

def test_failed_login(page):
    try:
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "invalid_user")
        page.fill("input[name='password']", "invalid_password")
        page.click("button[type='submit']")
        error_message = page.locator(".error-message").inner_text()
        assert error_message == "Invalid username or password."
    except Exception as e:
        pytest.fail(f"Test failed due to: {e}")

def test_alert_handling(page):
    try:
        page.goto("https://example.com/login")
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")
        page.wait_for_timeout(1000)  # Wait for potential alert
        page.on("dialog", lambda dialog: dialog.accept())
    except Exception as e:
        pytest.fail(f"Test failed due to: {e}")

def test_dropdown_selection(page):
    try:
        page.goto("https://example.com/login")
        page.select_option("select[name='role']", "admin")
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")
        assert page.url == "https://example.com/dashboard"
    except Exception as e:
        pytest.fail(f"Test failed due to: {e}")

def test_multiple_windows(page):
    try:
        page.goto("https://example.com/login")
        page.click("a[target='_blank']")  # Assuming this opens a new tab
        page.wait_for_timeout(1000)  # Wait for the new tab to open
        assert len(page.context.pages) > 1  # Check if a new tab is opened
    except Exception as e:
        pytest.fail(f"Test failed due to: {e}")