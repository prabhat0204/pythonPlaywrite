import asyncio
from playwright.async_api import async_playwright
import pytest

@pytest.mark.asyncio
async def test_handling_alerts():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        try:
            await page.goto('http://example.com')  # Replace with the actual URL
            await page.click('button#alertButton')  # Replace with the actual button selector
            
            # Wait for the alert and accept it
            dialog = await page.wait_for_event('dialog')
            await dialog.accept()
            
            # Add assertions to verify the result after handling the alert
            # Example: Check if a specific element is visible after the alert
            assert await page.is_visible('selector_after_alert')  # Replace with actual selector
            
        finally:
            await browser.close()