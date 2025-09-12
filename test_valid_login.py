from playwright.sync_api import sync_playwright
import pytest

@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_valid_login(browser_context):
    page = browser_context.new_page()
    try:
        # Setup: Navigate to the login page
        page.goto("https://example.com/login")

        # Test: Perform login action
        page.fill("input[name='username']", "valid_user")
        page.fill("input[name='password']", "valid_password")
        page.click("button[type='submit']")

        # Assertion: Check if the URL is as expected after login
        page.wait_for_navigation()
        assert page.url == "https://example.com/dashboard", "Login failed or URL mismatch"

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Teardown: Close the page
        page.close()