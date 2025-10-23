import asyncio
from playwright.async_api import async_playwright

class TestExample:
    async def setUp(self):
        # Initialize Playwright and browser
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=False)
        self.context = await self.browser.new_context()
        self.page = await self.context.new_page()

    async def tearDown(self):
        # Close browser and Playwright
        await self.context.close()
        await self.browser.close()
        await self.playwright.stop()

    async def test_example(self):
        # Navigate to the URL
        await self.page.goto("https://example.com")

        # Interact with an alert dialog
        async def handle_alert(dialog):
            print(f"Alert message: {dialog.message}")
            await dialog.accept()
        self.page.on("dialog", handle_alert)
        await self.page.evaluate("alert('Test Alert')")

        # Select an option from a dropdown and assert the selection
        dropdown_locator = self.page.locator("//select[@id='dropdown']")
        await dropdown_locator.select_option("option_value")
        selected_option = await dropdown_locator.input_value()
        assert selected_option == "option_value", f"Dropdown selection failed: {selected_option}"

        # Explicit wait for an element to be visible
        element_locator = self.page.locator("//div[@id='example-element']")
        await element_locator.wait_for(state="visible")
        assert await element_locator.is_visible(), "Element is not visible"

        # Handle multiple windows/tabs
        async with self.context.expect_page() as new_page_event:
            await self.page.click("//a[@id='new-tab-link']")
        new_page = await new_page_event.value
        await new_page.wait_for_load_state()
        print(f"New tab URL: {new_page.url}")
        assert new_page.url == "https://example.com/new-tab", f"Unexpected new tab URL: {new_page.url}"
        await new_page.close()

        # Perform complex user interactions
        await self.page.hover("//button[@id='hover-button']")
        await self.page.click("//button[@id='click-button']")
        await self.page.keyboard.type("Playwright Test")
        await self.page.mouse.move(100, 200)
        await self.page.mouse.click(100, 200)

        # Assertions for page content
        header_locator = self.page.locator("//h1[@id='header']")
        header_text = await header_locator.text_content()
        assert header_text == "Expected Header", f"Header text mismatch: {header_text}"

    async def run(self):
        await self.setUp()
        try:
            await self.test_example()
        finally:
            await self.tearDown()

if __name__ == "__main__":
    test = TestExample()
    asyncio.run(test.run())