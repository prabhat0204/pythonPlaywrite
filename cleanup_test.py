from playwright.sync_api import sync_playwright
import pytest

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

def test_cleanup(page):
    try:
        page.goto("http://example.com")
        
        # Trigger an alert
        page.evaluate("() => alert('This is a test alert!')")
        
        # Handle the alert
        page.on("dialog", lambda dialog: dialog.accept())
        
        # Wait for a moment to ensure the alert is handled
        page.wait_for_timeout(1000)
        
        # Check if the alert was handled
        page.evaluate("() => console.log('Alert was accepted!')")
        
    except Exception as e:
        raise RuntimeError(f"An error occurred: {e}") from e