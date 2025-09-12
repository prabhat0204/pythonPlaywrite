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

@pytest.fixture(scope="module")
async def page(browser_context):
    page = await browser_context.new_page()
    yield page
    await page.close()

@pytest.mark.asyncio
async def test_valid_login(page):
    await page.goto("https://example.com/login")
    assert await page.title() == "Login - Example"

    assert await page.locator("input[name='username']").is_visible()
    assert await page.locator("input[name='password']").is_visible()
    assert await page.locator("button[type='submit']").is_visible()

    await page.fill("input[name='username']", "testuser")
    await page.fill("input[name='password']", "password123")
    await page.click("button[type='submit']")

    await page.wait_for_url("https://example.com/dashboard")
    assert page.url == "https://example.com/dashboard"