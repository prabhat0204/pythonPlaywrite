import asyncio
from playwright.async_api import async_playwright

async def wait_for_element_to_be_visible(page, selector):
    await page.wait_for_selector(selector, state='visible')

async def wait_for_element_to_be_clickable(page, selector):
    await page.wait_for_selector(selector, state='attached')
    await page.wait_for_selector(selector, state='visible')

async def get_product_price(page, selector):
    await wait_for_element_to_be_visible(page, selector)
    return await page.locator(selector).inner_text()

async def handle_alert(page):
    dialog = await page.expect_dialog()
    await dialog.accept()

async def select_dropdown_option(page, selector, option_value):
    await page.select_option(selector, option_value)

async def test_login(page):
    await page.goto('https://example.com/login')
    await page.fill('input[name="username"]', 'testuser')
    await page.fill('input[name="password"]', 'password')
    await page.click('button[type="submit"]')
    await handle_alert(page)
    await wait_for_element_to_be_visible(page, 'div.success-message')

async def test_product_price(page):
    await page.goto('https://example.com/products')
    price = await get_product_price(page, 'span.product-price')
    assert price == '$19.99'

async def run_tests():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        await test_login(page)
        await test_product_price(page)
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run_tests())