import asyncio
from playwright.async_api import async_playwright

async def run_test():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        try:
            # Navigate to the login page
            await page.goto('https://example.com/login')

            # Fill in the username and password
            await page.fill('input[name="username"]', 'your_username')
            await page.fill('input[name="password"]', 'your_password')

            # Click the login button
            await page.click('button[type="submit"]')

            # Wait for navigation after login
            await page.wait_for_navigation()

            # Check for the presence of the sorting dropdown
            if await page.is_visible('select#sort'):
                # Select the sorting option from the dropdown
                await page.select_option('select#sort', 'price_high_to_low')

                # Wait for products to load
                await page.wait_for_selector('.product')

                # Extract product prices
                prices = await page.eval_on_selector_all('.product .price', 'elements => elements.map(el => parseFloat(el.textContent.replace("$", "")))')

                # Validate the sorting order
                if prices == sorted(prices, reverse=True):
                    print("Products are sorted from high to low price.")
                else:
                    print("Sorting validation failed.")
            else:
                print("Sorting dropdown is not available.")

        except Exception as e:
            print(f"An error occurred: {e}")

        finally:
            # Close the browser
            await browser.close()

if __name__ == "__main__":
    asyncio.run(run_test())