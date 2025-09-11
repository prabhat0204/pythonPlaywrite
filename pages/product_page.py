from playwright.async_api import Page, Locator
from typing import List

class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.sort_dropdown_selector = 'select#sort-options'
        self.price_selector = '.product-price'

    async def select_sort_option(self, option: str) -> None:
        await self.page.select_option(self.sort_dropdown_selector, option)

    async def get_product_prices(self) -> List[float]:
        await self.page.wait_for_selector(self.price_selector)
        price_elements = await self.page.query_selector_all(self.price_selector)
        return [float(await price.inner_text().replace('$', '').strip()) for price in price_elements]

    async def open_new_tab(self) -> Page:
        context = await self.page.context.new_context()
        new_page = await context.new_page()
        return new_page

    async def assert_element_visible(self, selector: str) -> None:
        assert await self.page.is_visible(selector)

    async def assert_inner_text(self, selector: str, expected_text: str) -> None:
        assert await self.page.inner_text(selector) == expected_text