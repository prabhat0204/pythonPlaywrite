import asyncio
from playwright.async_api import async_playwright, Page

class SearchTest:
    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()

            try:
                await self.navigate_to_search_page(page)
                await self.perform_search(page, "Playwright")
                await self.assert_search_results(page)
            except Exception as e:
                print(f"An error occurred: {e}")
            finally:
                await context.close()
                await browser.close()

    async def navigate_to_search_page(self, page: Page):
        await page.goto("https://example.com/search")

    async def perform_search(self, page: Page, query: str):
        await page.fill("input[name='q']", query)
        await page.click("button[type='submit']")
        await page.wait_for_selector(".search-results", timeout=5000)  # Wait for results to load

    async def assert_search_results(self, page: Page):
        results_count = await page.locator(".search-results").count()
        assert results_count > 0, "Assertion failed: No search results found. Please check the search query and page structure."

if __name__ == "__main__":
    test = SearchTest()
    asyncio.run(test.run())