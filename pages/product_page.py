from playwright.async_api import Page

class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.sort_dropdown_selector = 'select#sort-options'
        self.price_selector = '.product-price'

    async def select_sort_option(self, option: str):
        await self.page.select_option(self.sort_dropdown_selector, option)

    async def get_prices(self):
        prices = await self.page.locator(self.price_selector).all_text_contents()
        return [price.strip() for price in prices]

    async def validate_sorted_prices(self):
        prices = await self.get_prices()
        numeric_prices = [float(price.replace('$', '').replace(',', '')) for price in prices]
        return numeric_prices == sorted(numeric_prices)

    async def handle_alert(self):
        dialog = await self.page.wait_for_event('dialog')
        await dialog.accept()  # or dialog.dismiss()

    async def switch_to_new_tab(self):
        new_page = await self.page.context.new_page()
        await new_page.bring_to_front()
        return new_page

    async def perform_user_action(self):
        await self.page.hover('.product-item')
        await self.page.click('.add-to-cart-button')
        await self.page.fill('input#search', 'example search')
        await self.page.keyboard.press('Enter')

async def test_product_page_interactions(page: Page):
    product_page = ProductPage(page)
    await product_page.select_sort_option('price_asc')
    prices = await product_page.get_prices()
    print(prices)
    assert await product_page.validate_sorted_prices()  # Example assertion for sorted prices