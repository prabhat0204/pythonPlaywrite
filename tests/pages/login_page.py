import asyncio
from playwright.async_api import async_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.submit_button = page.locator('button[type="submit"]')
        self.welcome_message = page.locator('h1.welcome')

    async def fill_username(self, username):
        await self.username_input.fill(username)

    async def fill_password(self, password):
        await self.password_input.fill(password)

    async def submit(self):
        await self.submit_button.click()

    async def get_welcome_message(self):
        return await self.welcome_message.inner_text()

    async def get_current_url(self):
        return self.page.url

async def run(playwright):
    browser = await playwright.chromium.launch()
    context = await browser.new_context()
    page = await context.new_page()
    await page.goto('https://example.com/login')

    login_page = LoginPage(page)
    await login_page.fill_username('testuser')
    await login_page.fill_password('password123')
    await login_page.submit()

    welcome_message = await login_page.get_welcome_message()
    print(welcome_message)

    current_url = await login_page.get_current_url()
    print(current_url)

    await context.close()
    await browser.close()

asyncio.run(run(async_playwright()))