from playwright.async_api import async_playwright, Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")
        self.welcome_message = page.locator("h1.welcome")

    async def enter_username(self, username: str):
        await self.username_input.fill(username)

    async def enter_password(self, password: str):
        await self.password_input.fill(password)

    async def click_login(self):
        await self.login_button.click()

    async def is_welcome_message_visible(self):
        return await self.welcome_message.is_visible()

async def test_valid_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto("https://example.com/login")

        login_page = LoginPage(page)
        await login_page.enter_username("valid_user")
        await login_page.enter_password("valid_password")
        await login_page.click_login()

        await expect(page).to_have_url("https://example.com/dashboard")
        expect(await login_page.is_welcome_message_visible()).to_be_true()

        await browser.close()