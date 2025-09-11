from playwright.async_api import Page, async_playwright

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_items_locator = "//div[@class='cart-item']"

    async def get_cart_items(self):
        try:
            await self.page.wait_for_selector(self.cart_items_locator)
            cart_items = await self.page.locator(self.cart_items_locator).all_text_contents()
            return cart_items
        except Exception as e:
            print(f"An error occurred while retrieving cart items: {e}")
            return []

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto("https://example.com/cart")  # Replace with the actual cart URL
        cart_page = CartPage(page)
        items = await cart_page.get_cart_items()
        print(items)
        await browser.close()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())