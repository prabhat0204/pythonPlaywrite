import asyncio
import pytest
from playwright.async_api import async_playwright
from pages.login_page import LoginPage

@pytest.fixture
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_basic_login_form(browser_context):
    page = browser_context
    try:
        await page.goto("https://example.com/login")

        login_page = LoginPage(page)

        username_field = await login_page.get_username_field()
        password_field = await login_page.get_password_field()
        login_button = await login_page.get_login_button()

        assert await username_field.is_visible(), "Username field is not visible"
        assert await password_field.is_visible(), "Password field is not visible"
        assert await login_button.is_visible(), "Login button is not visible"

        assert await username_field.get_attribute("type") == "text", "Username field type is not text"
        assert await password_field.get_attribute("type") == "password", "Password field type is not password"

    except Exception as e:
        pytest.fail(f"Test failed due to an error: {e}")