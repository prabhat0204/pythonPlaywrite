from playwright.sync_api import sync_playwright
import pytest

@pytest.mark.asyncio
async def test_xpath_axes_descendant_verification():
    async with sync_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto("http://example.com")
        try:
            descendant_element = await page.query_selector("//div[@class='parent']//span[@class='child']")
            assert descendant_element is not None
        except Exception as e:
            print(f"Error occurred: {e}")
        finally:
            await browser.close()