from playwright.sync_api import Page, expect

class ProductsPage:
    def __init__(self, page: Page):
        self.page = page
        self.sorting_dropdown = self.page.locator("select.sorting-dropdown")
        self.low_to_high_option = self.page.locator("option[value='low-to-high']")
        self.product_prices = self.page.locator(".product-price")

    def sort_products_low_to_high(self):
        self.sorting_dropdown.click()
        self.low_to_high_option.click()
        self.page.wait_for_timeout(1000)  # Wait for products to be sorted

    def get_product_prices(self):
        prices = self.product_prices.all_text_contents()
        return [price.strip() for price in prices]