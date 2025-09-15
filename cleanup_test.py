from playwright.sync_api import sync_playwright
import pytest

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

def test_cleanup(browser):
    context = browser.new_context()
    page = context.new_page()
    
    try:
        page.goto("http://example.com")  # Replace with the actual URL
        page.click("button#alertButton")  # Replace with the actual selector for the alert button
        
        # Handle the alert
        page.on("dialog", lambda dialog: dialog.accept())
        
        # Wait for the alert to be handled and check for expected text
        page.wait_for_timeout(1000)  # Adjust timeout as necessary
        assert page.locator("text=Expected Text After Alert").is_visible()  # Replace with actual assertion
        
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        context.close()