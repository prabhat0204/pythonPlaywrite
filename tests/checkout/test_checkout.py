import asyncio
from playwright.async_api import async_playwright

async def test_checkout_process():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        # Step 1: Add items to the cart
        await page.goto('https://example.com')
        await page.click('selector-for-add-to-cart')

        # Step 2: Proceed to checkout
        await page.click('selector-for-checkout')

        # Step 3: Validate cart contents
        await page.wait_for_selector('selector-for-cart-validation')
        assert await page.inner_text('selector-for-cart-validation') == 'Expected Text'

        # Step 4: Process payment
        await page.fill('selector-for-payment', 'payment details')
        await page.click('selector-for-submit-payment')

        # Step 5: Confirm order
        await page.wait_for_selector('selector-for-order-confirmation')
        assert await page.inner_text('selector-for-order-confirmation') == 'Order Confirmed'

        # Handle JavaScript alerts
        page.on('dialog', lambda dialog: asyncio.create_task(dialog.accept()))

        # Example of handling multiple windows/tabs
        await page.click('selector-for-open-new-tab')
        new_page = await context.new_page()
        await new_page.goto('https://example.com/new-tab')
        await new_page.close()

        await browser.close()

if __name__ == "__main__":
    asyncio.run(test_checkout_process())