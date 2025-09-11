import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_xpath_methods(browser_context):
    page = browser_context.new_page()
    page.set_viewport_size({"width": 1920, "height": 1080})
    page.goto("http://example.com")

    try:
        # Example of using XPath to find an element
        element = page.locator("xpath=//h1")
        assert element.is_visible(), "Header is not visible"

        # Example of interacting with a dropdown
        dropdown = page.locator("select#dropdown")
        dropdown.select_option("option_value")
        selected_value = dropdown.input_value()
        assert selected_value == "option_value", "Dropdown selection did not match expected value"

        # Example of handling an alert
        page.evaluate("() => alert('Test Alert')")
        page.on("dialog", lambda dialog: dialog.accept())

        # Example of handling multiple tabs
        page.evaluate("() => window.open('http://example.com')")
        page.wait_for_timeout(1000)  # Wait for the new tab to open
        assert len(page.context.pages) == 2, "New tab did not open"

    except Exception as e:
        pytest.fail(f"Test failed due to an exception: {e}")
    finally:
        page.close()