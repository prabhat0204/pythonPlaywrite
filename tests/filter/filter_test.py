import asyncio
from playwright.async_api import async_playwright

class FilterTest:
    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            context = await browser.new_context()
            page = await context.new_page()

            try:
                await self.navigate_to_filter_page(page)
                await self.apply_filters(page)
                await self.assert_filtered_results(page)
            except Exception as e:
                print(f"An error occurred: {e}")
            finally:
                await context.close()
                await browser.close()

    async def navigate_to_filter_page(self, page):
        await page.goto("https://example.com/filter")
        await page.wait_for_selector("h1")  # Wait for the page to load

    async def apply_filters(self, page):
        await page.select_option("select#filter-dropdown", "option_value")  # Select an option from dropdown
        await page.click("button#apply-filters")  # Click the apply filters button
        await page.wait_for_timeout(2000)  # Wait for results to load

    async def assert_filtered_results(self, page):
        results = await page.locator("div.result-item").count()
        assert results > 0, "No results found after applying filters"

if __name__ == "__main__":
    asyncio.run(FilterTest().run())