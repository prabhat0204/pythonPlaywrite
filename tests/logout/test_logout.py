from playwright.sync_api import sync_playwright, expect
import pytest

@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_logout_flow(browser_context):
    page = browser_context.new_page()

    # Navigate to the login page
    page.goto("https://example.com/login")

    # Perform login
    page.fill("#username", "test_user")
    page.fill("#password", "test_password")
    page.click("#login_button")

    # Wait for successful login (e.g., dashboard page)
    expect(page).to_have_url("https://example.com/dashboard")

    # Perform logout
    page.click("#logout_button")

    # Wait for redirection to login page
    page.wait_for_url("https://example.com/login")

    # Validate redirection to login page
    expect(page).to_have_url("https://example.com/login")

    # Validate session termination
    storage_state = browser_context.storage_state()
    assert not storage_state["cookies"], "Cookies should be cleared after logout"
    assert not page.evaluate("window.localStorage.length"), "Local storage should be cleared after logout"
    assert not page.evaluate("window.sessionStorage.length"), "Session storage should be cleared after logout"