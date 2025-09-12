import asyncio
from playwright.async_api import async_playwright, Page, Locator

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page
        self.dropdown_locator = page.locator("select#dropdown")  # Adjust selector as needed

    async def select_option(self, option_value: str):
        await self.dropdown_locator.select_option(option_value)

    async def get_selected_option(self) -> str:
        return await self.dropdown_locator.evaluate("select => select.value")

async def login(page: Page):
    await page.fill("input#username", "your_username")  # Replace with actual username
    await page.fill("input#password", "your_password")  # Replace with actual password
    await page.click("button#login")

async def test_dropdown_sorting():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        await page.goto("https://example.com")  # Replace with the actual URL
        await login(page)  # Simulate login

        dropdown_page = DropdownPage(page)

        # Interact with the dropdown
        await dropdown_page.select_option("option_value")  # Replace with actual option value
        selected_value = await dropdown_page.get_selected_option()

        assert selected_value == "option_value", f"Expected 'option_value', but got '{selected_value}'"

        await context.close()
        await browser.close()

if __name__ == "__main__":
    asyncio.run(test_dropdown_sorting())