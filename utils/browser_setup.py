import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="session")
async def setup_browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={"width": 1280, "height": 720})
        
        # Handle alerts
        context.on("dialog", lambda dialog: dialog.accept())
        
        page = await context.new_page()
        yield page
        
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_example_flow(setup_browser):
    page = setup_browser
    await page.goto("https://example.com")
    
    # Example of filling a form
    await page.fill("input[name='username']", "testuser")
    await page.fill("input[name='password']", "password")
    await page.click("button[type='submit']")
    
    # Example of waiting for an element
    await page.wait_for_selector("h1")
    
    # Example of assertion
    assert await page.title() == "Expected Title"
    
    # Example of handling multiple tabs
    new_page = await page.context.new_page()
    await new_page.goto("https://example.com/another-page")
    await new_page.close()  # Close the new tab after use