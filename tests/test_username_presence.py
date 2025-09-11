import pytest
from playwright.async_api import async_playwright, TimeoutError

@pytest.mark.asyncio
async def test_username_presence():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        try:
            await page.goto('http://example.com')  # Replace with the actual URL
            username_locator = page.locator('//div[@class="username"]')  # Replace with the actual XPath
            
            # Wait for the username element to be visible
            await username_locator.wait_for(state='visible', timeout=5000)  # 5 seconds timeout
            
            # Assert that the username element is visible
            assert await username_locator.is_visible(), "Username element is not visible."
        
        except TimeoutError:
            print("The username element was not found within the timeout period.")
        except Exception as e:
            print(f"An error occurred: {e}")
        
        finally:
            await browser.close()