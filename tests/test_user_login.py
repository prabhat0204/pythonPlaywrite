import pytest
from playwright.async_api import async_playwright

class TestUserLogin:
    @pytest.fixture(scope="function")
    async def browser_context(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            context = await browser.new_context()
            yield context
            await context.close()
            await browser.close()

    async def test_successful_login(self, browser_context):
        page = await browser_context.new_page()
        try:
            await page.goto("https://example.com/login")
            await page.fill("input[name='username']", "valid_user")
            await page.fill("input[name='password']", "valid_password")
            await page.click("button[type='submit']")
            await page.wait_for_selector("text=Welcome, valid_user")
            assert await page.is_visible("text=Welcome, valid_user")
        except Exception as e:
            pytest.fail(f"Test failed due to: {e}")
        finally:
            await page.close()

    async def test_unsuccessful_login(self, browser_context):
        page = await browser_context.new_page()
        try:
            await page.goto("https://example.com/login")
            await page.fill("input[name='username']", "invalid_user")
            await page.fill("input[name='password']", "invalid_password")
            await page.click("button[type='submit']")
            await page.wait_for_selector("text=Invalid username or password")
            assert await page.is_visible("text=Invalid username or password")
        except Exception as e:
            pytest.fail(f"Test failed due to: {e}")
        finally:
            await page.close()