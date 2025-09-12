import asyncio
import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="module")
async def browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        yield browser
        await browser.close()

@pytest.fixture(scope="function")
async def page(browser):
    page = await browser.new_page()
    yield page
    await page.close()

async def handle_alert(page):
    try:
        await page.wait_for_event("dialog", timeout=5000)
        dialog = await page.wait_for_event("dialog")
        await dialog.accept()
    except Exception as e:
        print(f"No alert to handle: {e}")

@pytest.mark.asyncio
async def test_product_sort(page):
    await page.goto("https://example.com/login")
    
    # Perform login actions
    await page.fill("input[name='username']", "testuser")
    await page.fill("input[name='password']", "password")
    await page.click("button[type='submit']")
    
    await handle_alert(page)

    # Navigate to the products page
    await page.goto("https://example.com/products")
    
    # Select sorting option from dropdown
    await page.select_option("select#sort", "price_asc")
    
    # Wait for products to load
    await page.wait_for_selector(".product-price", timeout=5000)

    # Retrieve product prices
    prices = await page.query_selector_all(".product-price")
    price_values = [float(await price.inner_text()) for price in prices]

    # Validate the order of prices
    assert price_values == sorted(price_values), "Prices are not sorted correctly"

    # Handle multiple windows/tabs if applicable
    # Example: await page.click("a[target='_blank']") to open a new tab
    # new_page = await browser.new_page()
    # await new_page.goto("https://example.com/some-other-page")
    # await new_page.close()  # Close the new tab after use

    await handle_alert(page)