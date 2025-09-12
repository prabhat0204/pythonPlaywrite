import pytest
from playwright.async_api import async_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")
        self.error_message = page.locator("selector-for-error-message")
        self.dashboard_element = page.locator("selector-for-dashboard-element")

    async def login(self, username, password):
        await self.username_input.fill(username)
        await self.password_input.fill(password)
        await self.login_button.click()

@pytest.fixture(scope="module")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_successful_login(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    await page.goto("https://example.com/login")
    await login_page.login("valid_username", "valid_password")
    await page.wait_for_selector("selector-for-dashboard-element", timeout=5000)
    assert await login_page.dashboard_element.is_visible()
    await page.close()

@pytest.mark.asyncio
async def test_unsuccessful_login(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    await page.goto("https://example.com/login")
    await login_page.login("invalid_username", "invalid_password")
    await page.wait_for_selector("selector-for-error-message", timeout=5000)
    error_message = await login_page.error_message.inner_text()
    assert error_message == "Invalid credentials"
    await page.close()

@pytest.mark.asyncio
async def test_title_verification(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    assert await page.title() == "Login Page"
    await page.close()

@pytest.mark.asyncio
async def test_form_attributes(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    await page.goto("https://example.com/login")
    assert await login_page.username_input.get_attribute("required") == "true"
    assert await login_page.password_input.get_attribute("required") == "true"
    assert await login_page.login_button.is_visible()
    await page.close()

@pytest.mark.asyncio
async def test_css_properties(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    await page.goto("https://example.com/login")
    button_color = await login_page.login_button.evaluate("el => getComputedStyle(el).backgroundColor")
    assert button_color == "rgb(0, 123, 255)"  # Example color
    await page.close()

@pytest.mark.asyncio
async def test_valid_login(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    await page.goto("https://example.com/login")
    assert await page.title() == "Login Page"
    await login_page.username_input.wait_for(state="visible")
    await login_page.password_input.wait_for(state="visible")
    await login_page.login_button.wait_for(state="visible")
    await login_page.login("valid_username", "valid_password")
    await page.wait_for_url("https://example.com/dashboard", timeout=5000)
    assert page.url == "https://example.com/dashboard"
    await page.close()