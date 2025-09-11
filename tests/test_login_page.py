import pytest
from playwright.async_api import async_playwright, expect

@pytest.fixture(scope="module")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await context.close()
        await browser.close()

async def test_title(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    expect(await page.title()).toBe("Login Page")

async def test_login_form_attributes(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    expect(await page.locator("input[name='username']").is_visible()).toBeTrue()
    expect(await page.locator("input[name='password']").is_visible()).toBeTrue()
    expect(await page.locator("button[type='submit']").is_visible()).toBeTrue()

async def test_css_properties(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    button = page.locator("button[type='submit']")
    expect(await button.evaluate("el => getComputedStyle(el).backgroundColor")).toBe("rgb(0, 123, 255)")  # Example CSS check

async def test_valid_login(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    await page.fill("input[name='username']", "valid_user")
    await page.fill("input[name='password']", "valid_password")
    await page.click("button[type='submit']")
    expect(await page.url()).toBe("https://example.com/dashboard")

async def test_invalid_login(browser_context):
    page = browser_context
    await page.goto("https://example.com/login")
    await page.fill("input[name='username']", "invalid_user")
    await page.fill("input[name='password']", "invalid_password")
    await page.click("button[type='submit']")
    expect(await page.locator(".error-message").inner_text()).toBe("Invalid username or password.")