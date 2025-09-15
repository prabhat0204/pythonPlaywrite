import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto("http://example.com/login")
        # Perform login actions here
        page.fill("input#username", "your_username")
        page.fill("input#password", "your_password")
        page.click("button#login")
        yield page
        context.close()
        browser.close()

def test_product_sort_hilo(browser_context):
    page = browser_context
    # Select 'hilo' option in the product sorting dropdown
    page.select_option("select#product_sort", "hilo")
    # Retrieve and verify prices are sorted in descending order
    prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in page.query_selector_all(".product-price")]
    assert prices == sorted(prices, reverse=True), "Prices are not sorted high to low"

def test_product_sort_liho(browser_context):
    page = browser_context
    # Select 'lohi' option in the product sorting dropdown
    page.select_option("select#product_sort", "lohi")
    # Retrieve and verify prices are sorted in ascending order
    prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in page.query_selector_all(".product-price")]
    assert prices == sorted(prices), "Prices are not sorted low to high"

def test_multiple_selection(browser_context):
    page = browser_context
    # Verify the behavior of dropdown menus regarding multiple selections
    page.select_option("select#multi_select", ["option1", "option2"])
    selected_options = page.query_selector_all("select#multi_select option:checked")
    assert len(selected_options) == 2, "Two options should be selected"

if __name__ == "__main__":
    pytest.main()