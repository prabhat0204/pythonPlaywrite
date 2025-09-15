from playwright.sync_api import sync_playwright

def setup():
    global browser, context, page
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://example.com/login")
    # Perform login actions here
    page.fill("input#username", "your_username")
    page.fill("input#password", "your_password")
    page.click("button#login")

def teardown():
    context.close()
    browser.close()

def test_product_sort_hilo():
    setup()
    try:
        # Navigate to the product sorting page
        page.goto("http://example.com/products")
        
        # Select 'hilo' option in the dropdown
        page.select_option("select#product_sort", "hilo")
        
        # Verify prices are sorted in descending order
        prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in page.query_selector_all(".product-price")]
        assert prices == sorted(prices, reverse=True), "Prices are not sorted high to low"
    finally:
        teardown()

def test_product_sort_liho():
    setup()
    try:
        # Navigate to the product sorting page
        page.goto("http://example.com/products")
        
        # Select 'lohi' option in the dropdown
        page.select_option("select#product_sort", "lohi")
        
        # Verify prices are sorted in ascending order
        prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in page.query_selector_all(".product-price")]
        assert prices == sorted(prices), "Prices are not sorted low to high"
    finally:
        teardown()

def test_multiple_selection():
    setup()
    try:
        # Navigate to the multiple selection dropdown page
        page.goto("http://example.com/multiple-selection")
        
        # Select options from dropdowns
        page.select_option("select#single-select", "option1")
        page.select_option("select#multiple-select", ["option1", "option2"])
        
        # Verify that the main dropdown does not allow multiple selections
        assert page.query_selector("select#single-select").get_attribute("multiple") is None
        
        # Verify that the other dropdown allows multiple selections
        assert page.query_selector("select#multiple-select").get_attribute("multiple") == "true"
        
        selected_options = page.query_selector_all("select#multiple-select option:checked")
        assert len(selected_options) == 2, "Two options should be selected"
    finally:
        teardown()

if __name__ == "__main__":
    test_product_sort_hilo()
    test_product_sort_liho()
    test_multiple_selection()