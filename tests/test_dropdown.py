import asyncio
from playwright.async_api import async_playwright, Page, Locator

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")

    async def login(self, username: str, password: str):
        await self.username_input.fill(username)
        await self.password_input.fill(password)
        await self.login_button.click()

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page
        self.dropdown = page.locator("select#sortDropdown")

    async def select_sort_option(self, option: str):
        await self.dropdown.select_option(option)

    async def get_selected_option(self) -> str:
        return await self.dropdown.input_value()

async def run_test():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        # Navigate to the application URL
        await page.goto("https://example.com/login")

        # Login simulation
        login_page = LoginPage(page)
        await login_page.login("testuser", "testpassword")

        # Navigate to the dropdown page
        await page.goto("https://example.com/dropdown")

        # Interact with the dropdown
        dropdown_page = DropdownPage(page)
        await dropdown_page.select_sort_option("Z to A")

        # Verify the selected value
        selected_value = await dropdown_page.get_selected_option()
        assert selected_value == "Z to A", f"Expected 'Z to A', but got '{selected_value}'"

        # Teardown
        await context.close()
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run_test())