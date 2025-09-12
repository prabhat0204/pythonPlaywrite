import pytest
from playwright.sync_api import sync_playwright, TimeoutError

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

def test_multiple_selection(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/login")

    # Perform login actions
    page.fill("input[name='username']", "testuser")
    page.fill("input[name='password']", "password")
    page.click("button[type='submit']")

    # Wait for navigation and check if login was successful
    try:
        page.wait_for_url("https://example.com/dashboard", timeout=5000)
    except TimeoutError:
        assert False, "Login failed or took too long."

    # Navigate to the dropdown page
    page.goto("https://example.com/dropdown")

    # Ensure the dropdown is present before interacting
    dropdown = page.locator("select#multi-select")
    assert dropdown.count() > 0, "Dropdown not found."

    # Interact with the dropdown
    dropdown.select_option(["option1", "option2"])

    # Verify selections
    selected_options = dropdown.evaluate("select => Array.from(select.selectedOptions).map(option => option.value)")
    assert "option1" in selected_options, "Option 1 was not selected."
    assert "option2" in selected_options, "Option 2 was not selected."

    page.close()

def test_sorting_functionality(browser_context):
    page = browser_context.new_page()
    page.goto("https://example.com/sorting")

    # Interact with the dropdown for sorting
    sort_dropdown = page.locator("select#sortDropdown")
    assert sort_dropdown.count() > 0, "Sort dropdown not found."
    sort_dropdown.select_option("sortOption")

    # Verify sorting
    sorted_items = page.query_selector_all(".item")
    assert sorted_items[0].inner_text() == "Expected First Item"

    page.close()