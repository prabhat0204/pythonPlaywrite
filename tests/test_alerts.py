package tests

import asyncio
from playwright.async_api import async_playwright
from alert_handler import AlertHandler

class TestAlerts:
    async def setUp(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch()
        self.context = await self.browser.new_context()
        self.page = await self.context.new_page()
        await self.page.goto("https://valid-url.com")

    async def tearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_accept_alert(self):
        try:
            await self.page.click("button#alert")
            alert_handler = AlertHandler(self.page)
            await alert_handler.accept_alert()
        except Exception as e:
            assert False, f"Error accepting alert: {e}"

    async def test_dismiss_alert(self):
        try:
            await self.page.click("button#confirm")
            alert_handler = AlertHandler(self.page)
            await alert_handler.dismiss_alert()
        except Exception as e:
            assert False, f"Error dismissing alert: {e}"

    async def test_get_alert_text(self):
        try:
            await self.page.click("button#alert")
            alert_handler = AlertHandler(self.page)
            alert_text = await alert_handler.get_alert_text()
            assert alert_text == "Expected alert text"
        except Exception as e:
            assert False, f"Error retrieving alert text: {e}"

    async def test_prompt_alert(self):
        try:
            await self.page.click("button#prompt")
            alert_handler = AlertHandler(self.page)
            await alert_handler.send_input_to_prompt("Test input")
        except Exception as e:
            assert False, f"Error handling prompt alert: {e}"

    async def run_tests(self):
        try:
            await self.setUp()
            await self.test_accept_alert()
            await self.test_dismiss_alert()
            await self.test_get_alert_text()
            await self.test_prompt_alert()
        finally:
            await self.tearDown()

if __name__ == "__main__":
    asyncio.run(TestAlerts().run_tests())