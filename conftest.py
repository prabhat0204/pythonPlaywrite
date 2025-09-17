import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def test_alert_handling(browser_context):
    page = browser_context
    page.goto("http://example.com")
    page.click("button#alert")  # Assuming there's a button that triggers an alert
    alert = page.wait_for_event("dialog")
    assert alert.message() == "Expected alert message"
    alert.accept()

def test_dropdown_selection(browser_context):
    page = browser_context
    page.goto("http://example.com")
    page.select_option("select#dropdown", "option_value")  # Replace with actual selector and value
    assert page.locator("select#dropdown").input_value() == "option_value"

def test_explicit_wait(browser_context):
    page = browser_context
    page.goto("http://example.com")
    page.click("button#load")  # Assuming this button loads new content
    page.wait_for_selector("div#new-content")  # Wait for new content to appear
    assert page.locator("div#new-content").is_visible()

def test_multiple_windows(browser_context):
    page = browser_context
    page.goto("http://example.com")
    page.click("a#new-window")  # Assuming this link opens a new window
    new_page = page.context.wait_for_event("popup")
    new_page.wait_for_load_state("load")
    assert new_page.title() == "Expected Title"
    new_page.close()  # Close the new page after the test

def test_user_actions(browser_context):
    page = browser_context
    page.goto("http://example.com")
    page.fill("input#username", "testuser")
    page.fill("input#password", "password")
    page.click("button#submit")
    assert page.locator("h1").inner_text() == "Welcome, testuser!"

def test_xpath_css_locators(browser_context):
    page = browser_context
    page.goto("http://example.com")
    assert page.locator("xpath=//h1").inner_text() == "Expected Header"
    assert page.locator("css=.class-name").is_visible()  # Replace with actual class name