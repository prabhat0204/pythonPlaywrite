import asyncio
from playwright.async_api import async_playwright

class ProductSortTest:
    async def setup(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch()
        self.context = await self.browser.new_context()
        self.page = await self.context.new_page()

    async def teardown(self):
        await self.context.close()
        await self.browser.close()
        await self.playwright.stop()

    async def login(self):
        await self.page.goto('https://example.com/login')
        await self.page.fill('input[name="username"]', 'testuser')
        await self.page.fill('input[name="password"]', 'password')
        await self.page.click('button[type="submit"]')
        await self.page.wait_for_navigation()

    async def sort_products_hilo(self):
        await self.page.goto('https://example.com/products')
        await self.page.select_option('select#sort', 'price_desc')
        await self.page.wait_for_timeout(1000)  # Wait for sorting to complete

    async def verify_sorted_prices(self):
        prices = await self.page.query_selector_all('.product-price')
        price_values = [float(await price.inner_text()) for price in prices]
        assert price_values == sorted(price_values, reverse=True), "Prices are not sorted high to low"

    async def test_product_sort_hilo(self):
        await self.setup()
        try:
            await self.login()
            await self.sort_products_hilo()
            await self.verify_sorted_prices()
        finally:
            await self.teardown()

if __name__ == "__main__":
    test = ProductSortTest()
    asyncio.run(test.test_product_sort_hilo())