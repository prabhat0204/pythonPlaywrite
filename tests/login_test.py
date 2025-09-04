import asyncio
from playwright.async_api import async_playwright, Page, Locator

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input: Locator = page.locator('input[name="username"]')
        self.password_input: Locator = page.locator('input[name="password"]')
        self.submit_button: Locator = page.locator('button[type="submit"]')
        self.welcome_message: Locator = page.locator('h1.welcome')

    async def login(self, username: str, password: str):
        await self.username_input.fill(username)
        await self.password_input.fill(password)
        await self.submit_button.click()

    async def get_welcome_message(self) -> str:
        return await self.welcome_message.inner_text()

async def test_valid_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        login_page = LoginPage(page)

        await page.goto('https://example.com/login')
        await login_page.login('valid_username', 'valid_password')

        assert page.url == 'https://example.com/dashboard'
        welcome_message = await login_page.get_welcome_message()
        assert welcome_message == 'Welcome, valid_username!'

        await browser.close()

if __name__ == '__main__':
    asyncio.run(test_valid_login())