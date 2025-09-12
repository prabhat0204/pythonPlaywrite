from playwright.sync_api import sync_playwright

def test_dropdown_multiple_selections(page):
    # Test for dropdown that does not allow multiple selections
    single_select_dropdown = page.query_selector('#single-select')  # Replace with actual selector
    single_select_dropdown.select_option('option1')  # Replace with actual option value
    selected_options = single_select_dropdown.evaluate('el => el.selectedOptions')
    assert len(selected_options) == 1, "Single select dropdown should allow only one selection."

    # Test for dropdown that allows multiple selections
    multi_select_dropdown = page.query_selector('#multi-select')  # Replace with actual selector
    multi_select_dropdown.select_option(['option1', 'option2'])  # Replace with actual option values
    selected_options = multi_select_dropdown.evaluate('el => el.selectedOptions')
    assert len(selected_options) > 1, "Multi select dropdown should allow multiple selections."

def test_product_sorting(page):
    # Locate the sorting dropdown
    sorting_dropdown = page.query_selector('#sorting-dropdown')  # Replace with actual selector
    sorting_dropdown.select_option('low-to-high')  # Replace with actual option value

    # Retrieve and verify sorted product prices
    product_prices = page.query_selector_all('.product-price')  # Replace with actual selector
    prices = [float(price.inner_text()) for price in product_prices]
    assert prices == sorted(prices), "Product prices are not sorted from low to high."

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto('http://example.com')  # Replace with the actual URL

        test_dropdown_multiple_selections(page)
        test_product_sorting(page)

        browser.close()

if __name__ == "__main__":
    run_tests()