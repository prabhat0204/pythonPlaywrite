from playwright.sync_api import Page

class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.sort_dropdown_selector = 'select#sort-options'
        self.price_selector = '.product-price'

    def select_sort_option(self, option: str):
        self.page.select_option(self.sort_dropdown_selector, option)

    def get_prices(self):
        prices = self.page.locator(self.price_selector).all_text_contents()
        return [price.strip() for price in prices]

    def validate_sorted_prices(self):
        prices = self.get_prices()
        numeric_prices = [float(price.replace('$', '').replace(',', '')) for price in prices]
        return numeric_prices == sorted(numeric_prices)