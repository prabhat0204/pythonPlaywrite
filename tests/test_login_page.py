import pytest
from playwright.async_api import async_playwright

@pytest.fixture
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await browser.close()

async def test_basic_login_form(browser_context):
    page = browser_context
    await page.goto('https://example.com/login')
    username_field = await page.locator('input[name="username"]')
    password_field = await page.locator('input[name="password"]')
    login_button = await page.locator('button[type="submit"]')

    # Validate attributes
    assert await username_field.get_attribute('placeholder') == 'Enter username'
    assert await password_field.get_attribute('type') == 'password'
    assert await login_button.is_visible()

async def test_valid_login(browser_context):
    page = browser_context
    await page.goto('https://example.com/login')
    await page.fill('input[name="username"]', 'testuser')
    await page.fill('input[name="password"]', 'password123')
    await page.click('button[type="submit"]')

    # Assert URL after login
    assert page.url == 'https://example.com/dashboard'