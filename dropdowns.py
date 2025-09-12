from playwright.sync_api import sync_playwright

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Test Case: test_sort_dropdown_menu
            page.goto("http://example.com")  # Replace with actual URL
            page.select_option('dropdownId', 'Z to A')
            selected_option = page.locator('select#dropdownId').input_value()
            assert selected_option == 'Z to A', "Selected option is not 'Z to A'"

            # Test Case: test_multiple_selection
            page.select_option('dropdownId', ['option1', 'option2'])  # Replace with actual options
            selected_options = page.locator('select#dropdownId').all_inner_texts()
            assert 'option1' in selected_options and 'option2' in selected_options, "Multiple selection failed"

            # Test Case: test_product_sort_hilo
            page.goto("http://example.com")  # Replace with actual URL
            page.select_option('dropdownId', 'High to Low')
            prices = page.locator('.product-price').all_inner_texts()  # Replace with actual price locator
            assert prices == sorted(prices, reverse=True), "Prices are not sorted High to Low"

            # Test Case: test_product_sort_lohi
            page.goto("http://example.com")  # Replace with actual URL
            page.select_option('dropdownId', 'Low to High')
            prices = page.locator('.product-price').all_inner_texts()  # Replace with actual price locator
            assert prices == sorted(prices), "Prices are not sorted Low to High"

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    run_tests()