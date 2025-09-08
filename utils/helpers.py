import asyncio
from playwright.async_api import async_playwright

class HelperUtils:
    def __init__(self, page):
        self.page = page

    async def wait_for_element_visible(self, selector, timeout=5000):
        try:
            await self.page.wait_for_selector(selector, state='visible', timeout=timeout)
        except Exception as e:
            await self.log_error(f"Element {selector} not visible: {str(e)}")

    async def handle_alert(self):
        dialog = await self.page.expect_dialog()
        await dialog.accept()

    async def select_dropdown_option(self, selector, option_value):
        try:
            await self.page.select_option(selector, option_value)
        except Exception as e:
            await self.log_error(f"Failed to select option '{option_value}' in dropdown {selector}: {str(e)}")

    async def switch_to_new_window(self):
        new_page = await self.page.context.wait_for_event('page')
        await new_page.bring_to_front()
        return new_page

    async def log_error(self, error_message):
        print(f"Error: {error_message}")

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        utils = HelperUtils(page)

        try:
            await page.goto('https://example.com')
            await utils.wait_for_element_visible('h1')
            await utils.handle_alert()
            await utils.select_dropdown_option('#dropdown', 'option_value')
            new_page = await utils.switch_to_new_window()
            await new_page.wait_for_load_state('domcontentloaded')
        except Exception as e:
            await utils.log_error(str(e))
        finally:
            await context.close()
            await browser.close()

if __name__ == "__main__":
    asyncio.run(main())