from playwright.sync_api import sync_playwright
import pytest

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_handle_confirmation_alert(browser_context):
    page = browser_context.new_page()
    page.goto("http://example.com")  # Replace with the actual URL

    # Trigger the confirmation alert
    page.click("button#trigger-alert")  # Replace with the actual selector

    # Handle the confirmation alert
    page.on("dialog", lambda dialog: dialog.accept())

    # Validate the result after handling the alert
    page.wait_for_timeout(1000)  # Wait for the alert to be processed
    result_text = page.inner_text("div#result")  # Replace with the actual selector for result
    assert result_text == "Expected Result"  # Replace with the expected result

    page.close()