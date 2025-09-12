import pytest
from playwright.sync_api import sync_playwright, TimeoutError

@pytest.fixture(scope='function')
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

class DropdownPage:
    def __init__(self, page):
        self.page = page

    def select_option(self, dropdown_selector, option_value):
        dropdown = self.page.locator(dropdown_selector)
        dropdown.select_option(option_value)

    def get_selected_option(self, dropdown_selector):
        return self.page.locator(dropdown_selector).input_value()

@pytest.mark.parametrize("username, password", [("testuser", "password")])
def test_multiple_selection(browser_context, username, password):
    page = browser_context
    page.goto("https://example.com/login")

    # Perform login actions
    page.fill("input[name='username']", username)
    page.fill("input[name='password']", password)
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

@pytest.mark.parametrize("username, password", [("testuser", "password")])
def test_sorting_functionality(browser_context, username, password):
    page = browser_context
    page.goto("https://example.com/login")

    # Perform login actions
    page.fill("input[name='username']", username)
    page.fill("input[name='password']", password)
    page.click("button[type='submit']")

    # Wait for navigation and check if login was successful
    try:
        page.wait_for_url("https://example.com/dashboard", timeout=5000)
    except TimeoutError:
        assert False, "Login failed or took too long."

    # Navigate to the sorting page
    page.goto("https://example.com/sorting")

    # Ensure the sorting dropdown is present before interacting
    sort_dropdown = page.locator("select#sortDropdown")
    assert sort_dropdown.count() > 0, "Sort dropdown not found."
    sort_dropdown.select_option("sortOption")

    # Verify sorting
    sorted_items = page.query_selector_all(".item")
    assert sorted_items[0].inner_text() == "Expected First Item"