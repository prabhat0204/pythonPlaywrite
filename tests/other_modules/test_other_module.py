import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def browser_context():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context()
        yield context
        context.close()

def test_alert_handling(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com")
    
    # Handle alert dialog
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("button#trigger_alert")
    assert page.locator("div#alert_success").is_visible()

def test_dropdown_selection(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com")
    
    # Select dropdown option
    page.select_option("select#dropdown_id", value="option_value")
    selected_option = page.locator("select#dropdown_id").evaluate("el => el.value")
    assert selected_option == "option_value"

def test_explicit_wait(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com")
    
    # Wait for element to be visible
    page.wait_for_selector("div#dynamic_element", timeout=5000)
    assert page.locator("div#dynamic_element").is_visible()

def test_multiple_tabs(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com")
    
    # Open new tab and interact
    new_page = browser_context.new_page()
    new_page.goto("https://another-example.com")
    assert new_page.title() == "Another Example"

def test_user_actions(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com")
    
    # Hover over an element
    page.hover("div#hover_target")
    assert page.locator("div#hover_result").is_visible()
    
    # Drag and drop
    page.drag_and_drop("div#source", "div#target")
    assert page.locator("div#target").text_content() == "Dropped!"

def test_keyboard_interaction(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com")
    
    # Type into an input field
    page.fill("input#text_field", "Playwright Test")
    page.keyboard.press("Enter")
    assert page.locator("div#result").text_content() == "Playwright Test"

def test_xpath_locator(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com")
    
    # Locate element using XPath
    element = page.locator("//div[@id='xpath_target']")
    assert element.is_visible()