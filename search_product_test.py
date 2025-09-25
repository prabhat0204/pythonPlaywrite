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

def test_product_search(browser_context):
    page = browser_context.new_page()
    page.goto("http://example.com")  # Replace with the actual URL

    # Locate the search box using CSS and XPath
    search_box_css = page.locator("input[name='search']")  # Example CSS selector
    search_box_xpath = page.locator("//input[@name='search']")  # Example XPath

    # Wait for the search box to be visible
    search_box_css.wait_for(state="visible")

    # Enter search term and submit
    search_box_css.fill("test product")  # Replace with the actual search term
    search_box_css.press("Enter")  # Submitting the form

    # Wait for the results to load
    page.wait_for_selector("text='Expected Result'")  # Replace with actual expected result

    # Assert that expected results are present
    assert page.locator("text='Expected Result'").is_visible()  # Replace with actual expected result

    # Example of handling an alert if it appears
    page.on("dialog", lambda dialog: dialog.accept())  # Accept any alerts

    # Example of interacting with a dropdown if needed
    # dropdown = page.locator("select[name='dropdown']")
    # dropdown.select_option("option_value")  # Replace with actual option value

    page.close()