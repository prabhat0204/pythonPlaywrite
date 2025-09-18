import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

def test_alert_handling(page):
    page.goto("http://example.com")
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("button#alert-button")  # Example button that triggers an alert

def test_dropdown_selection(page):
    page.goto("http://example.com")
    page.select_option("select#dropdown", "option_value")  # Replace with actual selector and value

def test_explicit_waits(page):
    page.goto("http://example.com")
    page.wait_for_selector("div#content", timeout=5000)  # Wait for a specific element to appear
    assert page.is_visible("div#content")

def test_multiple_windows(page):
    page.goto("http://example.com")
    new_page = page.context.new_page()
    new_page.goto("http://example.com/another-page")
    assert new_page.title() == "Another Page Title"  # Replace with actual title

def test_user_actions(page):
    page.goto("http://example.com")
    page.mouse.click(100, 200)  # Click at specific coordinates
    page.keyboard.type("Hello, Playwright!")  # Type text into an input field
    page.mouse.move(150, 200)  # Move mouse to specific coordinates
    page.mouse.hover("div.hover-target")  # Hover over a specific element

def test_drag_and_drop(page):
    page.goto("http://example.com")
    page.drag_and_drop("div#source", "div#target")  # Replace with actual selectors

def test_locators(page):
    page.goto("http://example.com")
    element = page.locator("xpath=//div[@id='example']")
    assert element.is_visible()  # Check if the element is visible
    element.click()  # Click on the element if needed