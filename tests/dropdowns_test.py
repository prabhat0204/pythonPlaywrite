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

def test_sort_dropdown_menu(browser_context):
    page = browser_context.new_page()
    page.goto("http://example.com")  # Replace with the actual URL

    # Locate the dropdown and select 'Z to A'
    dropdown = page.locator("#dropdown-selector")  # Replace with the actual selector
    dropdown.select_option("Z to A")  # Replace with the actual value or label

    # Assert the selected value
    selected_value = dropdown.input_value()
    assert selected_value == "Z to A"  # Replace with the expected value

    page.close()