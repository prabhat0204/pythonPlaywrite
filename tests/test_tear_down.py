import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="function")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

class TestTearDown:
    
    async def test_example_case(self, browser_context):
        page = await browser_context.new_page()
        try:
            # Handling an alert
            await page.on('dialog', lambda dialog: dialog.accept())
            await page.goto("http://example.com")
            
            # Interacting with a dropdown
            await page.select_option("select#dropdown", "option_value")
            
            # Explicit wait
            await page.wait_for_selector("div#result")
            
            # User actions
            await page.click("button#submit")
            await page.fill("input#username", "test_user")
            await page.hover("div#hoverable")
            
            # Handling multiple tabs
            new_page = await browser_context.new_page()
            await new_page.goto("http://example.com/another")
            await new_page.close()
        
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await page.close()