import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto("http://example.com")  # Replace with the actual URL
        yield page
        context.close()
        browser.close()

def test_dropdown_sorting(browser):
    dropdown = browser.locator("select#sorting-dropdown")  # Replace with actual selector
    options = dropdown.locator("option")
    options_count = options.count()
    sorted_options = sorted([options.nth(i).inner_text() for i in range(options_count)])
    assert [options.nth(i).inner_text() for i in range(options_count)] == sorted_options

def test_multiple_selection(browser):
    single_select = browser.locator("select#single-select")  # Replace with actual selector
    multi_select = browser.locator("select#multi-select")  # Replace with actual selector

    # Test single selection
    single_select.select_option("option1")  # Replace with actual option value
    assert single_select.input_value() == "option1"

    # Test multiple selection
    multi_select.select_option(["option1", "option2"])  # Replace with actual option values
    selected_options = multi_select.selected_options()
    assert len(selected_options) == 2
    assert "option1" in selected_options
    assert "option2" in selected_options