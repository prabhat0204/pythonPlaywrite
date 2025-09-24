import asyncio
from playwright.async_api import async_playwright

class OtherTest:
    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            context = await browser.new_context()
            page = await context.new_page()

            await self.test_alerts_and_dialogs(page)
            await self.test_dropdowns(page)
            await self.test_multiple_windows(page)

            await context.close()
            await browser.close()

    async def test_alerts_and_dialogs(self, page):
        await page.goto("https://example.com/alerts")
        await page.click("button#alertButton")
        alert_text = await page.wait_for_event("dialog")
        assert alert_text.message == "Expected alert message"
        await alert_text.dismiss()

    async def test_dropdowns(self, page):
        await page.goto("https://example.com/dropdowns")
        dropdown = page.locator("select#dropdown")
        await dropdown.select_option("optionValue")
        selected_value = await dropdown.input_value()
        assert selected_value == "optionValue"

    async def test_multiple_windows(self, page):
        await page.goto("https://example.com/multiple-windows")
        await page.click("button#newWindowButton")
        new_page = await page.context.wait_for_event("page")
        await new_page.wait_for_load_state("load")
        assert await new_page.title() == "New Window Title"
        await new_page.close()

if __name__ == "__main__":
    asyncio.run(OtherTest().run())