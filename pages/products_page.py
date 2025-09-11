from playwright.sync_api import Page

class ProductsPage:
    def __init__(self, page: Page):
        self.page = page

    def sort_products(self):
        # Click on the sorting dropdown
        self.page.click('select#sort-dropdown')
        # Select the 'low-to-high' option
        self.page.select_option('select#sort-dropdown', 'low-to-high')

    def get_product_prices(self):
        # Retrieve and return the list of product prices
        prices = self.page.query_selector_all('.product-price')
        return [price.inner_text() for price in prices]