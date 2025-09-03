from playwright.async_api import async_playwright, Page

class LoginPage:
    USERNAME_SELECTOR = "input[name='username']"
    PASSWORD_SELECTOR = "input[name='password']"
    LOGIN_BUTTON_SELECTOR = "button[type='submit']"
    SUCCESS_ELEMENT_SELECTOR = "selector-for-success-element"  # Replace with actual selector

    def __init__(self, page: Page):
        self.page = page

    async def fill_username(self, username: str):
        await self.page.fill(self.USERNAME_SELECTOR, username)

    async def fill_password(self, password: str):
        await self.page.fill(self.PASSWORD_SELECTOR, password)

    async def submit(self):
        await self.page.click(self.LOGIN_BUTTON_SELECTOR)

    async def is_login_successful(self) -> bool:
        return await self.page.is_visible(self.SUCCESS_ELEMENT_SELECTOR)

async def run_login_test():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto("https://example.com/login")  # Replace with actual login URL

        login_page = LoginPage(page)
        await login_page.fill_username("your_username")  # Replace with actual username
        await login_page.fill_password("your_password")  # Replace with actual password
        await login_page.submit()

        if await login_page.is_login_successful():
            print("Login successful")
        else:
            print("Login failed")

        await browser.close()

if __name__ == "__main__":
    import asyncio
    asyncio.run(run_login_test())