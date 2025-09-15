from playwright.sync_api import sync_playwright
import pytest

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

def test_handle_confirmation_alert(browser):
    page = browser.new_page()
    try:
        page.goto("http://example.com")  # Replace with the actual URL

        # Trigger the confirmation alert
        page.click("button#trigger-alert")  # Replace with the actual selector

        # Handle the confirmation alert
        page.on("dialog", lambda dialog: dialog.accept())

        # Validate the result after handling the alert
        assert page.locator("div#result").inner_text() == "Alert accepted!"  # Replace with the actual validation
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        page.close()