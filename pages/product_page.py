from playwright.sync_api import sync_playwright, TimeoutError

class ProductPage:
    def __init__(self, page):
        self.page = page
        self.sort_dropdown = page.locator("select#sort")
        self.product_price_locator = page.locator(".product-price")

    def select_sorting_option(self, option_value):
        try:
            self.sort_dropdown.select_option(option_value)
            assert self.sort_dropdown.input_value() == option_value, "Sorting option not selected correctly."
        except TimeoutError:
            print("Dropdown selection timed out.")
        except Exception as e:
            print(f"An error occurred while selecting sorting option: {e}")

    def get_product_prices(self):
        try:
            prices = self.product_price_locator.all_text_contents()
            assert prices, "No prices found on the page."
            return [price.strip() for price in prices]
        except Exception as e:
            print(f"An error occurred while retrieving product prices: {e}")
            return []

def run(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    
    try:
        product_page = ProductPage(page)
        page.goto("https://example.com/products")
        page.wait_for_load_state("networkidle")  # Ensure the page is fully loaded
        
        product_page.select_sorting_option("price_asc")
        prices = product_page.get_product_prices()
        print(prices)
    finally:
        context.close()
        browser.close()

with sync_playwright() as playwright:
    run(playwright)