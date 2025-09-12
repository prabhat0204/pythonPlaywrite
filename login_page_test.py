import asyncio
from playwright.async_api import async_playwright

async def setup():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto("https://example.com/login")
        return page, browser

async def teardown(browser):
    await browser.close()

async def test_title_verification(page):
    assert await page.title() == "Expected Title"

async def test_form_attributes(page):
    assert await page.query_selector("input[name='username']").get_attribute("required") == "true"
    assert await page.query_selector("input[name='password']").get_attribute("required") == "true"

async def test_css_properties(page):
    button = await page.query_selector("button[type='submit']")
    assert await button.evaluate("element => getComputedStyle(element).backgroundColor") == "rgb(0, 123, 255)"  # Example color

async def test_valid_login(page):
    await page.fill("input[name='username']", "valid_user")
    await page.fill("input[name='password']", "valid_password")
    await page.click("button[type='submit']")
    await page.wait_for_url("https://example.com/dashboard")
    assert await page.url() == "https://example.com/dashboard"

async def test_invalid_login(page):
    await page.fill("input[name='username']", "invalid_user")
    await page.fill("input[name='password']", "invalid_password")
    await page.click("button[type='submit']")
    await page.wait_for_selector(".error-message")
    error_message = await page.query_selector(".error-message")
    assert await error_message.inner_text() == "Invalid credentials"

async def run_tests():
    page, browser = await setup()
    try:
        await test_title_verification(page)
        await test_form_attributes(page)
        await test_css_properties(page)
        await test_valid_login(page)
        await test_invalid_login(page)
    finally:
        await teardown(browser)

if __name__ == "__main__":
    asyncio.run(run_tests())