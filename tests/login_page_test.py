import asyncio
import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="module")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_login_flow(browser_context):
    page = await browser_context.new_page()
    
    # Navigate to the login page
    await page.goto("https://example.com/login")
    
    # Validate page title
    assert await page.title() == "Login - Example"
    
    # Check presence of form fields
    assert await page.is_visible("input[name='username']")
    assert await page.is_visible("input[name='password']")
    
    # Validate CSS properties of the login button
    login_button = await page.query_selector("button[type='submit']")
    assert await login_button.evaluate("el => getComputedStyle(el).backgroundColor") == "rgb(0, 123, 255)"  # Example RGB value
    
    # Test valid login
    await page.fill("input[name='username']", "valid_user")
    await page.fill("input[name='password']", "valid_password")
    await page.click("button[type='submit']")
    await page.wait_for_navigation()
    assert page.url == "https://example.com/dashboard"
    
    # Test invalid login
    await page.fill("input[name='username']", "invalid_user")
    await page.fill("input[name='password']", "invalid_password")
    await page.click("button[type='submit']")
    assert await page.is_visible("text=Invalid username or password")
    
    await page.close()