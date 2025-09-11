class ProductPage:
    def __init__(self, page):
        self.page = page

    async def select_sort_option(self, option):
        sort_dropdown = await self.page.query_selector('select.sort-options')
        await sort_dropdown.select_option(option)

    async def get_product_prices(self):
        price_elements = await self.page.query_selector_all('.product-price')
        prices = []
        for price_element in price_elements:
            price_text = await price_element.inner_text()
            prices.append(price_text)
        return prices