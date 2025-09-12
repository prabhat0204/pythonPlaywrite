import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def setup_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to login page
        page.goto("https://example.com/login")
        
        # Perform login actions
        page.fill("input[name='username']", "your_username")
        page.fill("input[name='password']", "your_password")
        page.click("button[type='submit']")
        
        # Wait for navigation to dashboard
        page.wait_for_navigation()
        
        yield page
        
        # Teardown: close the browser context
        context.close()
        browser.close()

def extract_prices(page):
    prices = page.query_selector_all(".product-price")
    return [float(price.inner_text().replace("$", "").replace(",", "")) for price in prices]

def test_product_sort_liho(setup_browser):
    page = setup_browser
    
    # Select 'High to Low' from the dropdown
    page.select_option("select#sort-dropdown", "high-to-low")
    
    # Wait for the page to update
    page.wait_for_timeout(2000)  # Adjust timeout as necessary
    
    # Extract and validate product prices
    prices = extract_prices(page)
    
    # Assert that prices are sorted in descending order
    assert len(prices) > 0, "No prices found"
    assert prices == sorted(prices, reverse=True), "Prices are not sorted correctly"