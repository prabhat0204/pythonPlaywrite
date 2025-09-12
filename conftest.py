import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_handle_alert(browser):
    page = browser.new_page()
    page.goto("http://example.com")
    page.click("button#alert")
    alert = page.wait_for_event("dialog")
    alert.accept()  # Accept the alert

def test_select_dropdown(browser):
    page = browser.new_page()
    page.goto("http://example.com")
    page.select_option("select#dropdown", "option_value")

def test_explicit_wait(browser):
    page = browser.new_page()
    page.goto("http://example.com")
    page.wait_for_selector("div#content", timeout=5000)

def test_implicit_wait(browser):
    page = browser.new_page()
    page.goto("http://example.com")
    page.set_default_timeout(5000)  # Set implicit wait for all actions
    page.click("button#implicit_wait")

def test_multiple_tabs(browser):
    page = browser.new_page()
    page.goto("http://example.com")
    page.click("a#new_tab")
    new_page = page.wait_for_event("popup")
    new_page.wait_for_load_state("load")

def test_user_actions(browser):
    page = browser.new_page()
    page.goto("http://example.com")
    page.hover("div#hoverable")
    page.click("button#clickable")

def test_xpath_locator(browser):
    page = browser.new_page()
    page.goto("http://example.com")
    element = page.locator("//div[@id='element_id']")
    assert element.is_visible()