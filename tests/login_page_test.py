import asyncio
from playwright.async_api import async_playwright, Page, Locator

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input: Locator = page.locator("input[name='username']")
        self.password_input: Locator = page.locator("input[name='password']")
        self.login_button: Locator = page.locator("button[type='submit']")
        self.error_message: Locator = page.locator(".error-message")

    async def login(self, username: str, password: str):
        await self.username_input.fill(username)
        await self.password_input.fill(password)
        await self.login_button.click()

    async def get_error_message(self) -> str:
        return await self.error_message.inner_text()

async def test_valid_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        login_page = LoginPage(page)
        
        try:
            await page.goto("https://example.com/login")
            await login_page.login("valid_user", "valid_password")
            assert await page.title() == "Dashboard", "Login failed, dashboard not reached."
        except Exception as e:
            print(f"Test failed: {e}")
        finally:
            await context.close()
            await browser.close()

async def test_invalid_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        login_page = LoginPage(page)
        
        try:
            await page.goto("https://example.com/login")
            await login_page.login("invalid_user", "invalid_password")
            error_message = await login_page.get_error_message()
            assert error_message == "Invalid username or password.", "Error message not displayed as expected."
        except Exception as e:
            print(f"Test failed: {e}")
        finally:
            await context.close()
            await browser.close()

async def run_tests():
    await test_valid_login()
    await test_invalid_login()

if __name__ == "__main__":
    asyncio.run(run_tests())