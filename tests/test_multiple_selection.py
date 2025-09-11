import asyncio
from playwright.async_api import async_playwright

class TestMultipleSelection:
    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            context = await browser.new_context()
            page = await context.new_page()

            try:
                await page.set_viewport_size({"width": 1280, "height": 800})
                await page.goto("https://example.com/login")

                # Perform login actions
                await page.fill("input[name='username']", "your_username")
                await page.fill("input[name='password']", "your_password")
                await page.click("button[type='submit']")
                await page.wait_for_navigation()

                # Interact with dropdowns
                await page.select_option("select#multiple-select", ["option1", "option2"])
                selected_values = await page.eval_on_selector("select#multiple-select", 
                    "select => Array.from(select.selectedOptions).map(option => option.value)")

                # Assert expected outcomes
                assert "option1" in selected_values
                assert "option2" in selected_values

            except Exception as e:
                print(f"An error occurred: {e}")
            finally:
                # Teardown
                await context.close()
                await browser.close()

if __name__ == "__main__":
    test = TestMultipleSelection()
    asyncio.run(test.run())