import pytest
from playwright.async_api import async_playwright
from pages.login_page import LoginPage

@pytest.fixture(scope="function")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_title_validation(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    assert await page.title() == "Expected Title"

@pytest.mark.asyncio
async def test_basic_login_form(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    login_page = LoginPage(page)
    assert await login_page.username_input.is_visible()
    assert await login_page.password_input.is_visible()
    assert await login_page.login_button.is_enabled()

@pytest.mark.asyncio
async def test_valid_login(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    login_page = LoginPage(page)
    await login_page.fill_username("valid_user")
    await login_page.fill_password("valid_password")
    await login_page.click_login()
    assert page.url == "https://example.com/dashboard"

@pytest.mark.asyncio
async def test_invalid_login(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    login_page = LoginPage(page)
    await login_page.fill_username("invalid_user")
    await login_page.fill_password("invalid_password")
    await login_page.click_login()
    error_message = await page.locator("text=Invalid credentials").inner_text()
    assert error_message == "Invalid credentials"

@pytest.mark.asyncio
async def test_alert_handling(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    page.on("dialog", lambda dialog: dialog.accept())
    await page.click("button#trigger-alert")

@pytest.mark.asyncio
async def test_dropdown_selection(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    await page.select_option("select#dropdown", "option_value")

@pytest.mark.asyncio
async def test_multiple_tabs(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    new_page = await page.context.new_page()
    await new_page.goto("https://example.com/another_page")
    assert await new_page.title() == "Another Page Title"
    await new_page.close() 

# pages/login_page.py
from playwright.async_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")

    async def fill_username(self, username: str):
        await self.username_input.fill(username)

    async def fill_password(self, password: str):
        await self.password_input.fill(password)

    async def click_login(self):
        await self.login_button.click()