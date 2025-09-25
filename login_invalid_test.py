import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser.new_page()
        browser.close()

@pytest.fixture
def setup_login_page(browser):
    browser.goto("https://example.com/login")  # Replace with actual login URL

def test_invalid_login(setup_login_page, browser):
    # Fill in invalid credentials
    browser.fill("input[name='username']", "invalid_user")  # Replace with actual selector
    browser.fill("input[name='password']", "invalid_pass")  # Replace with actual selector
    browser.click("button[type='submit']")  # Replace with actual selector

    # Assert the visibility of the error message
    error_message = browser.locator("text='Invalid username or password'")  # Replace with actual error message
    assert error_message.is_visible()