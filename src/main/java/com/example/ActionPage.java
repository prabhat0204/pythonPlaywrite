import asyncio
from playwright.async_api import async_playwright

class ActionPage:
    def __init__(self, browser):
        self.browser = browser
        self.page = None

    async def setup(self):
        self.page = await self.browser.new_page()

    async def teardown(self):
        await self.page.close()

    async def navigate_to(self, url):
        await self.page.goto(url)

    async def drag_and_drop(self, source_selector, target_selector):
        source = await self.page.query_selector(source_selector)
        target = await self.page.query_selector(target_selector)
        await source.drag_to(target)

    async def hover(self, selector):
        await self.page.hover(selector)

    async def type_text(self, selector, text):
        await self.page.fill(selector, text)

    async def press_key(self, selector, key):
        await self.page.press(selector, key)

    async def wait_for_element(self, selector):
        await self.page.wait_for_selector(selector)

    async def handle_alert(self):
        dialog = await self.page.expect_dialog()
        await dialog.accept()

    async def select_dropdown(self, selector, value):
        await self.page.select_option(selector, value)

    async def open_new_window(self):
        new_page = await self.browser.new_page()
        return new_page

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        action_page = ActionPage(browser)
        await action_page.setup()
        await action_page.navigate_to('https://example.com')
        await action_page.hover('#hover-element')
        await action_page.type_text('#input-field', 'Hello, World!')
        await action_page.press_key('#input-field', 'Enter')
        await action_page.drag_and_drop('#source-element', '#target-element')
        await action_page.handle_alert()
        await action_page.select_dropdown('#dropdown', 'option_value')
        new_window = await action_page.open_new_window()
        await new_window.goto('https://example.com/new')
        await action_page.teardown()
        await browser.close()

if __name__ == '__main__':
    asyncio.run(main())