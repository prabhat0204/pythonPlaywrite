import asyncio
from playwright.async_api import async_playwright
import pytest

@pytest.fixture(scope="module")
async def browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        yield browser
        await browser.close()

@pytest.fixture(scope="function")
async def page(browser):
    page = await browser.new_page()
    await page.goto("https://example.com/login")
    yield page
    await page.close()

async def login(page, username, password):
    await page.fill("input[name='username']", username)
    await page.fill("input[name='password']", password)
    await page.click("button[type='submit']")

async def assert_login_success(page):
    await page.wait_for_selector("text=Welcome", timeout=5000)
    assert await page.is_visible("text=Welcome")

@pytest.mark.asyncio
async def test_login_success(page):
    await login(page, "valid_user", "valid_password")
    await assert_login_success(page)

@pytest.mark.asyncio
async def test_login_failure(page):
    await login(page, "invalid_user", "invalid_password")
    await page.wait_for_selector("text=Invalid credentials", timeout=5000)
    assert await page.is_visible("text=Invalid credentials")