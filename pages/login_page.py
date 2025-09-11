from playwright.async_api import Page, async_playwright

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = self.page.locator("input[name='username']")
        self.password_input = self.page.locator("input[name='password']")
        self.login_button = self.page.locator("button[type='submit']")
        self.error_message_locator = self.page.locator(".error-message")
        self.success_indicator = self.page.locator(".success-indicator")

    async def navigate_to_login(self, url: str) -> None:
        await self.page.goto(url)

    async def fill_username(self, username: str) -> None:
        await self.username_input.fill(username)

    async def fill_password(self, password: str) -> None:
        await self.password_input.fill(password)

    async def click_login_button(self) -> None:
        await self.login_button.click()

    async def get_error_message(self) -> str:
        if await self.error_message_locator.is_visible():
            return await self.error_message_locator.inner_text()
        return ""

    async def is_dashboard_visible(self) -> bool:
        return await self.success_indicator.is_visible()

    async def login(self, username: str, password: str) -> bool:
        await self.fill_username(username)
        await self.fill_password(password)
        await self.click_login_button()
        await self.page.wait_for_load_state("networkidle")
        return await self.is_dashboard_visible()

async def run_test():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        login_page = LoginPage(page)
        await login_page.navigate_to_login("https://example.com/login")
        
        assert await login_page.login("valid_user", "valid_password")
        
        await context.close()
        await browser.close()

if __name__ == "__main__":
    import asyncio
    asyncio.run(run_test())