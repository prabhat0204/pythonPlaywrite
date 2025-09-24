import asyncio
from playwright.async_api import async_playwright, Page, expect

async def test_checkout_process():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        # Handle JavaScript alerts
        page.on('dialog', lambda dialog: asyncio.create_task(dialog.accept()))

        # Step 1: Add items to the cart
        await page.goto('https://example.com/products')
        await page.locator('css=selector-for-product').click()
        await page.locator('css=selector-for-add-to-cart').click()

        # Step 2: Proceed to checkout
        await page.goto('https://example.com/cart')
        await page.locator('css=selector-for-proceed-to-checkout').click()

        # Step 3: Validate cart contents
        await page.wait_for_selector('css=.cart-item')
        expect(await page.locator('css=.cart-item')).to_have_count(1)

        # Step 4: Process payment
        await page.fill("css=selector-for-card-number", "4111111111111111")
        await page.fill("css=selector-for-expiry-date", "12/23")
        await page.fill("css=selector-for-cvc", "123")
        await page.locator("css=selector-for-submit-payment").click()

        # Step 5: Confirm order
        await page.wait_for_selector("css=selector-for-confirmation-message")
        expect(await page.locator("css=selector-for-confirmation-message")).to_have_text("Thank you for your order!")

        # Example of handling multiple windows/tabs
        await page.click('text=Open New Tab')
        new_page = await context.new_page()
        await new_page.goto('https://example.com/new-tab')
        await new_page.close()

        await browser.close()

if __name__ == "__main__":
    asyncio.run(test_checkout_process())