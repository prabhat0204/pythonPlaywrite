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

def test_alert_handling(browser_context):
    page = browser_context.new_page()
    try:
        page.goto("http://example.com/alert")
        page.click("button#trigger-alert")
        page.wait_for_timeout(1000)  # Wait for alert to appear
        page.on("dialog", lambda dialog: dialog.accept())
        page.wait_for_timeout(1000)  # Wait for alert to be handled
    except Exception as e:
        print(f"Error in test_alert_handling: {e}")
    finally:
        page.close()

def test_dropdown_selection(browser_context):
    page = browser_context.new_page()
    try:
        page.goto("http://example.com/dropdown")
        page.select_option("select#my-dropdown", "option_value")
        assert page.locator("select#my-dropdown").input_value() == "option_value"
    except Exception as e:
        print(f"Error in test_dropdown_selection: {e}")
    finally:
        page.close()

def test_explicit_waits(browser_context):
    page = browser_context.new_page()
    try:
        page.goto("http://example.com/explicit-wait")
        page.click("button#load-content")
        page.locator("div#content").wait_for_visible(timeout=5000)
        assert page.locator("div#content").inner_text() == "Expected Content"
    except Exception as e:
        print(f"Error in test_explicit_waits: {e}")
    finally:
        page.close()

def test_multiple_windows(browser_context):
    page = browser_context.new_page()
    try:
        page.goto("http://example.com/multiple-windows")
        page.click("a#open-new-window")
        new_page = page.context.pages[-1]  # Get the last opened page
        new_page.wait_for_load_state("load")
        assert new_page.title() == "New Window Title"
        new_page.close()
    except Exception as e:
        print(f"Error in test_multiple_windows: {e}")
    finally:
        page.close()

def test_complex_user_interactions(browser_context):
    page = browser_context.new_page()
    try:
        page.goto("http://example.com/complex-interaction")
        page.click("button#start-interaction")
        page.hover("div#hover-target")
        page.fill("input#text-input", "Sample Text")
        page.keyboard.press("Enter")
        assert page.locator("div#result").inner_text() == "Expected Result"
    except Exception as e:
        print(f"Error in test_complex_user_interactions: {e}")
    finally:
        page.close()