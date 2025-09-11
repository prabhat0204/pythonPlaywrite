import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="module")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_product_sort_hilo(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/products")

    # Sort products high to low
    await page.select_option("select#sort", "price_desc")

    # Wait for products to be sorted
    await page.wait_for_selector(".product")

    # Verify the products are sorted correctly
    products = await page.query_selector_all(".product .price")
    prices = [float(await product.inner_text().replace("$", "")) for product in products]
    
    assert prices == sorted(prices, reverse=True)

    await page.close()