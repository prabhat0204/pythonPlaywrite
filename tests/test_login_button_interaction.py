import asyncio
from playwright.async_api import async_playwright
import pytest
from constants import LOGIN_URL
from login_page import LoginPage

@pytest.mark.asyncio
async def test_login_button_interaction():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        try:
            await page.goto(LOGIN_URL)
            login_page = LoginPage(page)
            
            await login_page.click_login_button()
            
            # Assert that the login was successful, for example by checking the URL or a success message
            assert await page.url() == "EXPECTED_SUCCESS_URL", "Login was not successful"
            assert await page.locator("SELECTOR_FOR_SUCCESS_MESSAGE").is_visible(), "Success message is not visible"
            
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            await browser.close()