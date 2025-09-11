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

async def test_example_case():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto('http://example.com')

        await wait_for_element_to_be_visible(page, 'css_selector')

        page.on('dialog', lambda dialog: dialog.accept())

        await select_dropdown(page, 'dropdown_selector', 'option_value')

        price_elements = await page.query_selector_all('price_selector')
        prices = await extract_prices(price_elements)

        # Handling multiple windows/tabs
        new_page = await context.new_page()
        await new_page.goto('http://example.com/new_tab')
        await wait_for_element_to_be_visible(new_page, 'new_tab_selector')
        await new_page.close()

        await context.close()
        await browser.close()