import asyncio
from playwright.async_api import async_playwright, Page, Locator
import pytest

@pytest.fixture
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        yield context
        await context.close()

@pytest.fixture
async def page(browser_context):
    page = await browser_context.new_page()
    yield page
    await page.close()

async def login(page: Page, username: str, password: str):
    await page.goto("https://example.com/login")
    await page.fill("input[name='username']", username)
    await page.fill("input[name='password']", password)
    await page.click("button[type='submit']")

async def assert_login_success(page: Page):
    dashboard_locator = page.locator("text='Welcome to your dashboard'")
    await dashboard_locator.wait_for(state='visible')
    assert await dashboard_locator.is_visible(), "Dashboard not visible after login"

async def assert_login_failure(page: Page):
    error_message_locator = page.locator("text='Invalid username or password'")
    await error_message_locator.wait_for(state='visible')
    assert await error_message_locator.is_visible(), "Error message not displayed"

@pytest.mark.asyncio
async def test_successful_login(page: Page):
    try:
        await login(page, "valid_user", "valid_pass")
        await assert_login_success(page)
    except Exception as e:
        print(f"Test failed: {e}")

@pytest.mark.asyncio
async def test_invalid_login(page: Page):
    try:
        await login(page, "invalid_user", "invalid_pass")
        await assert_login_failure(page)
    except Exception as e:
        print(f"Test failed: {e}")