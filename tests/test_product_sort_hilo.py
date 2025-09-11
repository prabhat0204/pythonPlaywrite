import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="module")
async def setup_teardown():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_product_sort_hilo(setup_teardown):
    page = setup_teardown
    
    # Navigate to the login page
    await page.goto("https://example.com/login")
    
    # Perform login
    await page.fill("input[name='username']", "your_username")
    await page.fill("input[name='password']", "your_password")
    await page.click("button[type='submit']")
    
    # Wait for navigation after login
    await page.wait_for_navigation()
    
    # Select the dropdown option for sorting
    await page.select_option("select#sort", "hilo")
    
    # Wait for the products to load
    await page.wait_for_selector(".product-price")
    
    # Retrieve and validate the displayed prices
    prices = await page.query_selector_all(".product-price")
    price_values = [float(await price.inner_text().replace("$", "").replace(",", "")) for price in prices]
    
    # Assert that the prices are sorted high to low
    assert price_values == sorted(price_values, reverse=True)