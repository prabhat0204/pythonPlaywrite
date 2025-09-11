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

@pytest.mark.asyncio
async def test_basic_login_form(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    
    # Verify attributes of username and password fields
    username_input = page.locator("input[name='username']")
    password_input = page.locator("input[name='password']")
    login_button = page.locator("button[type='submit']")
    
    assert await username_input.is_visible()
    assert await password_input.is_visible()
    assert await login_button.is_visible()
    
    # Check attributes
    assert await username_input.get_attribute("placeholder") == "Enter your username"
    assert await password_input.get_attribute("placeholder") == "Enter your password"

@pytest.mark.asyncio
async def test_login_functionality(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    
    # Fill in the login form
    await page.fill("input[name='username']", "testuser")
    await page.fill("input[name='password']", "password123")
    await page.click("button[type='submit']")
    
    # Assert URL after login
    await page.wait_for_navigation()
    assert page.url == "https://example.com/dashboard"