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

@pytest.fixture
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()

def test_sort_dropdown(page):
    page.goto("URL_OF_THE_PAGE")
    page.select_option("SELECTOR_FOR_DROPDOWN", "VALUE_TO_SELECT")
    page.wait_for_selector("SELECTOR_FOR_SORTED_ITEMS")
    assert page.locator("SELECTOR_FOR_SORTED_ITEMS").count() > 0

def test_multiple_selection(page):
    page.goto("URL_OF_THE_PAGE")
    page.select_option("SELECTOR_FOR_MULTIPLE_SELECTION", ["VALUE1", "VALUE2"])
    selected_values = page.locator("SELECTOR_FOR_MULTIPLE_SELECTION").all_inner_texts()
    assert "VALUE1" in selected_values
    assert "VALUE2" in selected_values

def test_product_sort_high_to_low(page):
    page.goto("URL_OF_THE_PAGE")
    page.select_option("SELECTOR_FOR_SORTING", "HIGH_TO_LOW")
    page.wait_for_selector("SELECTOR_FOR_SORTED_ITEMS")
    assert page.locator("SELECTOR_FOR_SORTED_ITEMS").count() > 0

def test_product_sort_low_to_high(page):
    page.goto("URL_OF_THE_PAGE")
    page.select_option("SELECTOR_FOR_SORTING", "LOW_TO_HIGH")
    page.wait_for_selector("SELECTOR_FOR_SORTED_ITEMS")
    assert page.locator("SELECTOR_FOR_SORTED_ITEMS").count() > 0

def test_alert_handling(page):
    page.goto("URL_OF_THE_PAGE")
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("SELECTOR_FOR_ALERT_TRIGGER")  # Trigger the alert
    # Additional assertions can be added here to verify the state after alert handling

def test_multiple_windows(page):
    page.goto("URL_OF_THE_PAGE")
    with page.context.new_page() as new_page:
        new_page.goto("URL_OF_THE_NEW_PAGE")
        assert new_page.title() == "EXPECTED_TITLE"  # Validate the new page title
        new_page.close()