import asyncio
from playwright.async_api import async_playwright

class TestDropdowns:
    async def setup_method(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch()
        self.page = await self.browser.new_page()

    async def teardown_method(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_dropdown_sorting(self):
        await self.page.goto('URL_OF_PRODUCT_PAGE')
        await self.page.wait_for_selector('SELECTOR_FOR_DROPDOWN')
        await self.page.select_option('SELECTOR_FOR_DROPDOWN', 'Z to A')
        
        selected_value = await self.page.locator('SELECTOR_FOR_DROPDOWN').input_value()
        assert selected_value == 'Z to A', "Dropdown selection did not match expected value."

        await self.page.wait_for_selector('SELECTOR_FOR_PRODUCT_PRICES')
        prices = await self.page.locator('SELECTOR_FOR_PRODUCT_PRICES').all_text_contents()
        prices = [float(price.replace('$', '').replace(',', '')) for price in prices]
        sorted_prices = sorted(prices, reverse=True)
        assert prices == sorted_prices, "Product prices are not sorted in descending order."

    async def test_multiple_selection(self):
        await self.page.goto('URL_OF_PRODUCT_PAGE')
        await self.page.wait_for_selector('SELECTOR_FOR_MULTIPLE_DROPDOWN')
        await self.page.select_option('SELECTOR_FOR_MULTIPLE_DROPDOWN', ['Option1', 'Option2'])
        
        selected_values = await self.page.locator('SELECTOR_FOR_MULTIPLE_DROPDOWN').all_selected_options()
        assert set(selected_values) == {'Option1', 'Option2'}, "Multiple selection did not match expected values."

    async def test_alert_handling(self):
        await self.page.goto('URL_OF_ALERT_PAGE')
        await self.page.wait_for_selector('SELECTOR_FOR_ALERT_BUTTON')
        await self.page.click('SELECTOR_FOR_ALERT_BUTTON')
        
        await self.page.wait_for_event('dialog')
        dialog = await self.page.wait_for_event('dialog')
        assert dialog.message() == 'Expected alert message', "Alert message did not match expected value."
        await dialog.accept()