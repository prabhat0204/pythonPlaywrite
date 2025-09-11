from playwright.async_api import Page, async_playwright

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    async def click(self, selector: str):
        await self.page.click(selector)

    async def fill(self, selector: str, value: str):
        await self.page.fill(selector, value)

    async def wait_for_selector(self, selector: str):
        await self.page.wait_for_selector(selector)

    async def close(self):
        await self.page.context.close()

    async def handle_alert(self):
        dialog = await self.page.wait_for_event('dialog')
        await dialog.accept()

    async def select_dropdown(self, selector: str, value: str):
        await self.page.select_option(selector, value)

    async def switch_to_new_tab(self):
        new_page = await self.page.context.wait_for_event('page')
        return new_page

    async def hover(self, selector: str):
        await self.page.hover(selector)

    async def drag_and_drop(self, source_selector: str, target_selector: str):
        source = self.page.locator(source_selector)
        target = self.page.locator(target_selector)
        await source.wait_for(state='visible')
        await target.wait_for(state='visible')
        await source.drag_to(target)