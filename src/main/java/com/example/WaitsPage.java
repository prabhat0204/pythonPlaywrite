import asyncio
from playwright.async_api import async_playwright

class WaitsPage:
    def __init__(self, browser):
        self.browser = browser
        self.page = None

    async def setup(self):
        self.page = await self.browser.new_page()

    async def teardown(self):
        await self.page.close()

    async def wait_for_element_to_be_visible(self, selector):
        await self.page.wait_for_selector(selector, state='visible')

    async def wait_for_element_to_be_present(self, selector):
        await self.page.wait_for_selector(selector, state='attached')

    async def wait_for_element_to_be_enabled(self, selector):
        await self.page.wait_for_selector(selector, state='enabled')

    async def wait_for_element_to_have_text(self, selector, text):
        await self.page.wait_for_function(
            f'selector => document.querySelector("{selector}").innerText.includes("{text}")',
            selector
        )

    async def click_element(self, selector):
        await self.wait_for_element_to_be_visible(selector)
        await self.wait_for_element_to_be_enabled(selector)
        await self.page.click(selector)

    async def fill_input(self, selector, value):
        await self.wait_for_element_to_be_visible(selector)
        await self.page.fill(selector, value)

    async def safe_click(self, selector):
        try:
            await self.click_element(selector)
        except Exception as e:
            print(f"Error clicking element {selector}: {e}")

    async def safe_fill(self, selector, value):
        try:
            await self.fill_input(selector, value)
        except Exception as e:
            print(f"Error filling input {selector}: {e}")

async def run(playwright):
    browser = await playwright.chromium.launch()
    waits_page = WaitsPage(browser)
    await waits_page.setup()

    # Example usage
    await waits_page.page.goto('https://example.com')
    await waits_page.safe_fill('#input-field', 'Test Value')
    await waits_page.safe_click('#submit-button')

    await waits_page.teardown()
    await browser.close()

async def main():
    async with async_playwright() as playwright:
        await run(playwright)

if __name__ == '__main__':
    asyncio.run(main())