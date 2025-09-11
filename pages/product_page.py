from playwright.sync_api import sync_playwright, TimeoutError

class ProductPage:
    def __init__(self, page):
        self.page = page
        self.sort_dropdown = page.locator("select#sort-options")
        self.product_prices = page.locator(".product-price")

    def select_sorting_option(self, option_value):
        try:
            self.page.wait_for_load_state("networkidle")
            if self.sort_dropdown.is_visible():
                self.sort_dropdown.select_option(option_value)
            else:
                raise Exception("Sort dropdown is not visible.")
        except TimeoutError:
            print("Timeout while waiting for the dropdown to be visible.")
        except Exception as e:
            print(f"Error selecting sorting option: {e}")

    def get_product_prices(self):
        try:
            self.page.wait_for_load_state("networkidle")
            if self.product_prices.count() > 0:
                return [price.inner_text() for price in self.product_prices]
            else:
                raise Exception("No product prices found.")
        except TimeoutError:
            print("Timeout while waiting for product prices to load.")
        except Exception as e:
            print(f"Error retrieving product prices: {e}")
            return []

def run(playwright):
    browser = playwright.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    
    product_page = ProductPage(page)
    page.goto("https://example.com/products")
    
    product_page.select_sorting_option("price-asc")
    prices = product_page.get_product_prices()
    
    print(prices)
    
    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)