import asyncio
import pytest
from playwright.async_api import async_playwright
from utils.helpers import login_helper

class TestDropdowns:
    @pytest.fixture(scope="function")
    async def setup_browser(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()
            yield page
            await context.close()
            await browser.close()

    async def test_multiple_selection(self, setup_browser):
        page = setup_browser
        await login_helper(page)  # Helper function to log in
        await page.goto("URL_OF_THE_PAGE_WITH_DROPDOWN")

        dropdown = await page.query_selector("SELECTOR_FOR_DROPDOWN")
        await dropdown.select_option(["option1", "option2"])  # Select multiple options

        selected_options = await dropdown.evaluate("element => Array.from(element.selectedOptions).map(option => option.value)")
        assert "option1" in selected_options
        assert "option2" in selected_options

    async def test_sort_dropdown_menu(self, setup_browser):
        page = setup_browser
        await login_helper(page)  # Helper function to log in
        await page.goto("URL_OF_THE_PRODUCT_PAGE")

        dropdown = await page.query_selector("SELECTOR_FOR_SORT_DROPDOWN")
        await dropdown.select_option("SORT_OPTION")  # Select sorting option

        # Extract product prices after sorting
        prices = await page.query_selector_all("SELECTOR_FOR_PRODUCT_PRICES")
        extracted_prices = [float(await price.inner_text()) for price in prices]

        # Validate sorting order
        assert extracted_prices == sorted(extracted_prices)