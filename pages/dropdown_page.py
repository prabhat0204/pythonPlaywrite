from playwright.async_api import Page, Locator

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page
        self.dropdown_locator = page.locator('select')

    async def wait_for_dropdown(self):
        await self.dropdown_locator.wait_for(state='visible')

    async def select_options(self, options: list):
        if await self.is_multiple():
            await self.dropdown_locator.select_option(options)
        else:
            raise ValueError("Dropdown does not allow multiple selections.")

    async def is_multiple(self) -> bool:
        return await self.dropdown_locator.get_attribute('multiple') is not None

    async def close(self):
        await self.page.close()