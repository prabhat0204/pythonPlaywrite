import asyncio
from playwright.async_api import async_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_locator = page.locator("input[name='username']")
        self.password_locator = page.locator("input[name='password']")
        self.submit_button_locator = page.locator("button[type='submit']")
        self.welcome_message_locator = page.locator("text=Welcome")

    async def navigate(self):
        await self.page.goto("https://example.com/login")

    async def fill_credentials(self, username, password):
        await self.username_locator.fill(username)
        await self.password_locator.fill(password)

    async def submit(self):
        await self.submit_button_locator.click()

    async def is_welcome_visible(self):
        return await self.welcome_message_locator.is_visible()

async def run(playwright):
    browser = await playwright.chromium.launch()
    context = await browser.new_context()
    page = await context.new_page()
    
    login_page = LoginPage(page)
    
    try:
        await login_page.navigate()
        await login_page.fill_credentials("testuser", "password123")
        await login_page.submit()
        
        assert await login_page.is_welcome_visible()
        print("Login successful, welcome message is visible.")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        await context.close()
        await browser.close()

asyncio.run(run(async_playwright()))