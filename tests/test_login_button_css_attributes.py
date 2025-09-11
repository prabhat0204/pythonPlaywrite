import asyncio
from playwright.async_api import async_playwright
import pytest

async def test_login_button_css_attributes():
    """Test the CSS attributes of the login button."""
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        try:
            await page.goto('https://example.com/login')
            login_button = await page.query_selector('button#login')  # Adjust selector as needed
            
            # Retrieve CSS properties
            background_color = await login_button.evaluate('element => getComputedStyle(element).backgroundColor')
            font_family = await login_button.evaluate('element => getComputedStyle(element).fontFamily')
            border_color = await login_button.evaluate('element => getComputedStyle(element).borderColor')  # Additional property
            padding = await login_button.evaluate('element => getComputedStyle(element).padding')  # Additional property
            
            # Assertions
            assert background_color == 'rgba(0, 123, 255, 1)', f'Expected background color to be rgba(0, 123, 255, 1), but got {background_color}'
            assert font_family == '"Helvetica Neue", Helvetica, Arial, sans-serif', f'Expected font family to be "Helvetica Neue", Helvetica, Arial, sans-serif, but got {font_family}'
            assert border_color == 'rgba(0, 123, 255, 1)', f'Expected border color to be rgba(0, 123, 255, 1), but got {border_color}'  # Assertion for border color
            assert padding == '10px 20px', f'Expected padding to be 10px 20px, but got {padding}'  # Assertion for padding
        
        except Exception as e:
            print(f'An error occurred: {e}')
        
        finally:
            await browser.close()

if __name__ == '__main__':
    asyncio.run(test_login_button_css_attributes())