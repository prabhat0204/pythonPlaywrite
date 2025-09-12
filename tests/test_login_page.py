import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
class TestLoginPage:
    @pytest.fixture(scope="module")
    async def browser(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            yield browser
            await browser.close()

    @pytest.fixture(scope="function")
    async def page(self, browser):
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await context.close()

    async def test_successful_login(self, page):
        await page.goto("https://example.com/login")
        await page.fill("input[name='username']", "valid_user")
        await page.fill("input[name='password']", "valid_password")
        await page.click("button[type='submit']")
        await page.wait_for_selector("text=Welcome", timeout=5000)
        assert await page.is_visible("text=Welcome")

    async def test_unsuccessful_login(self, page):
        await page.goto("https://example.com/login")
        await page.fill("input[name='username']", "invalid_user")
        await page.fill("input[name='password']", "invalid_password")
        await page.click("button[type='submit']")
        await page.wait_for_selector("text=Invalid credentials", timeout=5000)
        assert await page.is_visible("text=Invalid credentials")