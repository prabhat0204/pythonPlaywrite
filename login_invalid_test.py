import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_invalid_login(browser_context):
    page = browser_context.new_page()
    page.goto("http://example.com/login")  # Replace with the actual login URL

    # Fill in invalid credentials
    page.fill("input[name='username']", "invalid_user")  # Replace with actual selector
    page.fill("input[name='password']", "invalid_pass")  # Replace with actual selector

    # Click the login button
    page.click("button[type='submit']")  # Replace with actual selector

    # Assert the visibility of the error message
    error_message = page.locator("text='Invalid username or password'")  # Replace with actual error message
    assert error_message.is_visible()

    page.close()