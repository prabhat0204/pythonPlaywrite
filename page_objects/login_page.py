import asyncio
from playwright.async_api import async_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_locator = page.locator("input[name='username']")
        self.password_locator = page.locator("input[name='password']")
        self.submit_button_locator = page.locator("button[type='submit']")
        self.welcome_message_locator = page.locator("h1.welcome")

    async def fill_username(self, username):
        await self.username_locator.fill(username)

    async def fill_password(self, password):
        await self.password_locator.fill(password)

    async def submit(self):
        await self.submit_button_locator.click()

    async def get_welcome_message(self):
        return await self.welcome_message_locator.inner_text()

async def run(playwright):
    browser = await playwright.chromium.launch()
    context = await browser.new_context()
    page = await context.new_page()
    
    login_page = LoginPage(page)
    
    try:
        await page.goto("https://example.com/login")
        await login_page.fill_username("testuser")
        await login_page.fill_password("password123")
        await login_page.submit()
        
        welcome_message = await login_page.get_welcome_message()
        print(welcome_message)
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        await context.close()
        await browser.close()

asyncio.run(run(async_playwright()))