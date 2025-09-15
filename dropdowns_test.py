from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto("http://example.com/login")
        
        # Perform login actions here
        page.fill("input#username", "your_username")
        page.fill("input#password", "your_password")
        page.click("button#login")

        # Test Case: test_product_sort_hilo
        page.select_option("select#product_sort", "hilo")
        prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in page.query_selector_all(".product-price")]
        assert prices == sorted(prices, reverse=True), "Prices are not sorted high to low"

        # Test Case: test_product_sort_liho
        page.select_option("select#product_sort", "lohi")
        prices = [float(price.inner_text().replace('$', '').replace(',', '')) for price in page.query_selector_all(".product-price")]
        assert prices == sorted(prices), "Prices are not sorted low to high"

        # Test Case: test_multiple_selection
        page.select_option("select#multi_select", ["option1", "option2"])
        selected_options = page.query_selector_all("select#multi_select option:checked")
        assert len(selected_options) == 2, "Two options should be selected"

        context.close()
        browser.close()

if __name__ == "__main__":
    run_tests()