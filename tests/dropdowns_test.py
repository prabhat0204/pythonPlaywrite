import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

@pytest.fixture(scope="function")
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()

def test_single_select(page):
    page.goto("https://example.com/dropdown")
    dropdown = page.locator("select#single-select")
    dropdown.select_option("option1")
    assert dropdown.input_value() == "option1"

def test_multiple_select(page):
    page.goto("https://example.com/dropdown")
    multi_select = page.locator("select#multi-select")
    multi_select.select_option(["option1", "option2"])
    selected_options = multi_select.evaluate("el => Array.from(el.selectedOptions).map(option => option.value)")
    assert "option1" in selected_options
    assert "option2" in selected_options

def test_dropdown_alert(page):
    page.goto("https://example.com/dropdown")
    page.locator("button#alert-button").click()
    page.on("dialog", lambda dialog: dialog.accept())
    assert page.locator("text=Alert accepted").is_visible()