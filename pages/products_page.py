from playwright.sync_api import Page

class ProductsPage:
    def __init__(self, page: Page):
        self.page = page

    def sort_products(self, order: str):
        # Click on the sorting dropdown
        self.page.click('select#sort-dropdown')
        # Select the specified sorting option
        self.page.select_option('select#sort-dropdown', order)

    def get_product_prices(self):
        # Retrieve and return the list of product prices
        prices = self.page.query_selector_all('.product-price')
        return [price.inner_text() for price in prices]