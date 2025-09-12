from playwright.async_api import async_playwright

async def wait_for_element_to_be_visible(page, selector):
    await page.wait_for_selector(selector, state='visible')

async def wait_for_element_to_be_clickable(page, selector):
    await page.wait_for_selector(selector, state='attached')
    await page.wait_for_selector(selector, state='visible')

async def handle_alert(page):
    def accept_dialog(dialog):
        await dialog.accept()
    page.on('dialog', accept_dialog)

async def select_from_dropdown(page, dropdown_selector, value):
    await page.select_option(dropdown_selector, value)

async def switch_to_new_tab(page):
    new_page = await page.context.wait_for_event('page')
    await new_page.bring_to_front()

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        try:
            # Example usage of the wait methods
            await page.goto('https://example.com')
            await wait_for_element_to_be_visible(page, 'selector')
            await wait_for_element_to_be_clickable(page, 'selector')
            await handle_alert(page)
            await select_from_dropdown(page, 'select#dropdown', 'value')
            await switch_to_new_tab(page)
        finally:
            await context.close()
            await browser.close()

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())