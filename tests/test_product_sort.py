import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="function")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

async def handle_alert(page):
    try:
        await page.wait_for_event("dialog", timeout=5000)
        dialog = await page.wait_for_event("dialog")
        await dialog.accept()
    except Exception:
        pass

@pytest.mark.asyncio
async def test_product_sort_hilo(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    
    # Login process
    await page.fill("input[name='username']", "your_username")
    await page.fill("input[name='password']", "your_password")
    await page.click("button[type='submit']")
    
    # Handle any alerts
    await handle_alert(page)
    
    # Sorting products: Price: High to Low
    await page.select_option("select#sort", "price_high_to_low")
    
    # Explicit wait for products to load
    await page.wait_for_selector(".product-price")
    
    # Retrieve and validate product prices
    prices = await page.eval_on_selector_all(".product-price", "elements => elements.map(el => parseFloat(el.innerText.replace('$', '')))")
    assert prices == sorted(prices, reverse=True), "Prices are not sorted from high to low"
    
    await page.close()

@pytest.mark.asyncio
async def test_product_sort_liho(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    
    # Login process
    await page.fill("input[name='username']", "your_username")
    await page.fill("input[name='password']", "your_password")
    await page.click("button[type='submit']")
    
    # Handle any alerts
    await handle_alert(page)
    
    # Sorting products: Price: Low to High
    await page.select_option("select#sort", "price_low_to_high")
    
    # Explicit wait for products to load
    await page.wait_for_selector(".product-price")
    
    # Retrieve and validate product prices
    prices = await page.eval_on_selector_all(".product-price", "elements => elements.map(el => parseFloat(el.innerText.replace('$', '')))")
    assert prices == sorted(prices), "Prices are not sorted from low to high"
    
    await page.close()