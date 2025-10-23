import pytest
from playwright.sync_api import sync_playwright, expect

@pytest.fixture(scope="function")
def setup():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def test_search_functionality(setup):
    page = setup
    # Navigate to the search page
    page.goto("https://example.com")

    # Fill the search input field
    search_input = page.locator("css=input#search")
    search_input.fill("query")

    # Click the search button
    search_button = page.locator("css=button#search")
    search_button.click()

    # Wait for search results to appear
    search_results = page.locator("css=div.search-results")
    search_results.wait_for(state="visible")

    # Assert that search results are visible
    expect(search_results).to_be_visible()

    # Validate the content of the search results
    expect(search_results).to_have_text("Expected Result")

def test_filter_functionality(setup):
    page = setup
    # Navigate to the search page
    page.goto("https://example.com")

    # Apply a filter from a dropdown
    filter_dropdown = page.locator("css=select#filter")
    filter_dropdown.select_option("filter_value")

    # Click the apply filter button
    apply_filter_button = page.locator("css=button#apply-filter")
    apply_filter_button.click()

    # Wait for filtered results to appear
    filtered_results = page.locator("css=div.filtered-results")
    filtered_results.wait_for(state="visible")

    # Assert that filtered results are visible
    expect(filtered_results).to_be_visible()

    # Validate the content of the filtered results
    expect(filtered_results).to_have_text("Filtered Result")

def test_alert_handling(setup):
    page = setup
    # Navigate to the page with an alert
    page.goto("https://example.com/alert")

    # Trigger the alert
    trigger_alert_button = page.locator("css=button#trigger-alert")
    trigger_alert_button.click()

    # Handle the alert dialog
    alert_handled = False
    def handle_dialog(dialog):
        nonlocal alert_handled
        dialog.accept()
        alert_handled = True
    page.on("dialog", handle_dialog)

    # Assert that the alert was handled successfully
    assert alert_handled, "Alert was not handled successfully"
    success_message = page.locator("css=div.alert-success")
    expect(success_message).to_be_visible()

def test_multiple_tabs(setup):
    page = setup
    # Navigate to the main page
    page.goto("https://example.com")

    # Open a new tab and navigate to another page
    context = page.context
    new_page = context.new_page()
    new_page.goto("https://example.com/new-tab")

    # Assert that the new tab loaded successfully
    new_tab_content = new_page.locator("css=div.new-tab-content")
    new_tab_content.wait_for(state="visible")
    expect(new_tab_content).to_be_visible()

def test_user_interactions(setup):
    page = setup
    # Navigate to the page with interactive elements
    page.goto("https://example.com/interactions")

    # Hover over a button
    hover_button = page.locator("css=button#hover")
    hover_button.hover()

    # Assert that the hover effect is visible
    hover_effect = page.locator("css=div.hover-effect")
    hover_effect.wait_for(state="visible")
    expect(hover_effect).to_be_visible()

    # Drag and drop an element
    source = page.locator("css=#source")
    target = page.locator("css=#target")
    source.drag_to(target)

    # Assert that the drag-and-drop action was successful
    success_message = page.locator("css=div.drag-success")
    success_message.wait_for(state="visible")
    expect(success_message).to_be_visible()

    # Perform a keyboard action
    page.keyboard.press("Enter")

    # Assert that the keyboard action triggered the expected result
    keyboard_result = page.locator("css=div.keyboard-result")
    keyboard_result.wait_for(state="visible")
    expect(keyboard_result).to_be_visible()