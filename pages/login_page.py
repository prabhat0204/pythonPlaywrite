import pytest
from playwright.async_api import Page, async_playwright

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_locator = self.page.locator("input[name='username']")
        self.password_locator = self.page.locator("input[name='password']")
        self.login_button_locator = self.page.locator("button[type='submit']")
        self.error_message_locator = self.page.locator(".error-message")

    async def navigate_to_login(self, url: str):
        await self.page.goto(url)

    async def fill_username(self, username: str):
        await self.username_locator.fill(username)

    async def fill_password(self, password: str):
        await self.password_locator.fill(password)

    async def click_login(self):
        await self.login_button_locator.click()

    async def get_error_message(self) -> str:
        return await self.error_message_locator.inner_text()

    async def get_page_title(self) -> str:
        return await self.page.title()

    async def get_placeholder_texts(self) -> tuple:
        username_placeholder = await self.username_locator.get_attribute("placeholder")
        password_placeholder = await self.password_locator.get_attribute("placeholder")
        return username_placeholder, password_placeholder

    async def get_login_button_css_attributes(self) -> str:
        return await self.login_button_locator.evaluate("el => getComputedStyle(el).cssText")

@pytest.mark.asyncio
async def test_valid_login(page: Page):
    login_page = LoginPage(page)
    await login_page.navigate_to_login("http://example.com/login")
    await login_page.fill_username("valid_user")
    await login_page.fill_password("valid_password")
    await login_page.click_login()
    assert await page.title() == "Dashboard"

@pytest.mark.asyncio
async def test_invalid_login(page: Page):
    login_page = LoginPage(page)
    await login_page.navigate_to_login("http://example.com/login")
    await login_page.fill_username("invalid_user")
    await login_page.fill_password("invalid_password")
    await login_page.click_login()
    assert await login_page.get_error_message() == "Invalid credentials"

@pytest.fixture(scope="function")
async def page():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await context.close()
        await browser.close()