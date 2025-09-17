import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

def test_handle_alert(page):
    page.goto("URL_WITH_ALERT")
    page.click("BUTTON_TRIGGERING_ALERT")
    page.on("dialog", lambda dialog: dialog.accept())  # Accept the alert

def test_select_dropdown(page):
    page.goto("URL_WITH_DROPDOWN")
    page.select_option("SELECTOR_FOR_DROPDOWN", "VALUE_TO_SELECT")

def test_explicit_wait(page):
    page.goto("URL")
    page.wait_for_selector("SELECTOR", timeout=5000)  # Explicit wait
    page.click("SELECTOR")

def test_implicit_wait(page):
    page.goto("URL")
    page.wait_for_selector("SELECTOR", timeout=5000)  # Implicit wait

def test_multiple_tabs(page):
    page.goto("URL")
    page.click("LINK_OPENING_NEW_TAB")
    new_page = page.context.wait_for_event("popup")  # Wait for the new tab to open
    new_page.wait_for_load_state("load")
    new_page.close()  # Teardown for the new tab

def test_user_actions(page):
    page.goto("URL")
    page.hover("SELECTOR_TO_HOVER")
    page.click("SELECTOR_TO_CLICK")
    page.fill("INPUT_SELECTOR", "text to input")
    page.press("INPUT_SELECTOR", "Enter")

def test_xpath_css_locators(page):
    page.goto("URL")
    page.click("xpath=//button[@id='submit']")  # Using XPath
    page.click("css=.button-class")  # Using CSS selector