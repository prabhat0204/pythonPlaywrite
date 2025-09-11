class ProductPage:
    def __init__(self, page):
        self.page = page

    def select_sort_option(self, option):
        sort_dropdown = self.page.locator('select.sort-options')
        sort_dropdown.select_option(option)

    def get_product_prices(self):
        price_elements = self.page.locator('.product-price')
        prices = [price.inner_text() for price in price_elements]
        return prices