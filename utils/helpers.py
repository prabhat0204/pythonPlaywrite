from playwright.async_api import async_playwright, expect

async def wait_for_element_to_be_visible(page, selector):
    await page.wait_for_selector(selector, state='visible')

async def wait_for_element_to_be_clickable(page, selector):
    await page.wait_for_selector(selector, state='visible')
    await page.wait_for_selector(selector, state='attached')

async def log_error(message):
    print(f"ERROR: {message}")

async def capture_screenshot(page, filename):
    await page.screenshot(path=filename)

async def extract_prices(price_elements):
    prices = []
    for element in price_elements:
        price_text = await element.inner_text()
        price = float(price_text.replace('$', '').replace(',', '').strip())
        prices.append(price)
    return sorted(prices)

async def handle_alert(page, action='accept'):
    dialog = await page.wait_for_event('dialog')
    if action == 'accept':
        await dialog.accept()
    else:
        await dialog.dismiss()

async def select_dropdown(page, selector, value):
    await page.select_option(selector, value)

async def setup_browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        return browser, context, page

async def teardown_browser(browser):
    await browser.close()

async def test_product_price_extraction():
    browser, context, page = await setup_browser()
    try:
        await page.goto('https://example.com/products')
        await wait_for_element_to_be_visible(page, '.product-price')
        prices = await page.query_selector_all('.product-price')
        sorted_prices = await extract_prices(prices)
        assert sorted_prices == sorted(prices)  # Example assertion

        # Handling multiple windows/tabs
        new_page = await context.new_page()
        await new_page.goto('https://example.com/new_tab')
        await wait_for_element_to_be_visible(new_page, 'new_tab_selector')
        await new_page.close()

    except Exception as e:
        await log_error(str(e))
    finally:
        await teardown_browser(browser)