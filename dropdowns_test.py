from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto("http://example.com/login")
        # Perform login actions here
        page.fill("input#username", "your_username")
        page.fill("input#password", "your_password")
        page.click("button#login")

        test_product_sort_hilo(page)
        test_product_sort_liho(page)
        test_multiple_selection(page)

        context.close()
        browser.close()

def test_product_sort_hilo(page):
    # Select 'hilo' option in the product sorting dropdown
    page.select_option("select#product_sort", "hilo")
    # Retrieve and verify prices are sorted in descending order
    prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in page.query_selector_all(".product-price")]
    assert prices == sorted(prices, reverse=True), "Prices are not sorted high to low"

def test_product_sort_liho(page):
    # Select 'lohi' option in the product sorting dropdown
    page.select_option("select#product_sort", "lohi")
    # Retrieve and verify prices are sorted in ascending order
    prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in page.query_selector_all(".product-price")]
    assert prices == sorted(prices), "Prices are not sorted low to high"

def test_multiple_selection(page):
    # Verify the behavior of dropdown menus regarding multiple selections
    page.select_option("select#multi_select", ["option1", "option2"])
    selected_options = page.query_selector_all("select#multi_select option:checked")
    assert len(selected_options) == 2, "Two options should be selected"

if __name__ == "__main__":
    run_tests()