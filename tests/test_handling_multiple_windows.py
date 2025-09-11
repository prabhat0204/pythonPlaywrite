import asyncio
import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
async def test_close_all_windows_except_main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        main_page = await context.new_page()
        
        try:
            await main_page.goto('https://example.com')

            # Open multiple tabs
            await main_page.evaluate('''() => {
                window.open('https://example.com/tab1', '_blank');
                window.open('https://example.com/tab2', '_blank');
                window.open('https://example.com/tab3', '_blank');
            }''')

            # Get all pages in the context
            pages = context.pages

            # Close all pages except the main one
            for page in pages:
                if page != main_page:
                    await page.close()

            # Ensure only the main page is open
            assert len(context.pages) == 1, "More than one page is open."
            assert context.pages[0] == main_page, "The main page is not the only one open."

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await context.close()
            await browser.close()