from playwright.sync_api import sync_playwright

class ProductPage:
    def __init__(self, page):
        self.page = page
        self.sort_dropdown_selector = 'select#sort-options'
        self.product_price_selector = '.product-price'

    def select_sort_option(self, option_value):
        self.page.locator(self.sort_dropdown_selector).select_option(option_value)

    def get_product_prices(self):
        prices = self.page.locator(self.product_price_selector).all_text_contents()
        return [price.strip() for price in prices]

def run_product_page_example():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        page.goto('https://example.com/products')
        
        product_page = ProductPage(page)
        product_page.select_sort_option('price-asc')
        
        prices = product_page.get_product_prices()
        print(prices)
        
        context.close()
        browser.close()

if __name__ == "__main__":
    run_product_page_example()