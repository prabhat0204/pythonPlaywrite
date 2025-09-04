import asyncio
import logging
from playwright.async_api import async_playwright

# Configure logging
logging.basicConfig(level=logging.INFO)

class LoginPage:
    def __init__(self, page):
        self.page = page

    async def fill_username(self, username: str):
        try:
            await self.page.fill('#username', username)
        except Exception as e:
            logging.error(f"Error filling username: {e}")

    async def fill_password(self, password: str):
        try:
            await self.page.fill('#password', password)
        except Exception as e:
            logging.error(f"Error filling password: {e}")

    async def submit(self):
        try:
            await self.page.click('#loginButton')
        except Exception as e:
            logging.error(f"Error clicking login button: {e}")

    async def is_welcome_visible(self):
        try:
            await self.page.wait_for_selector('#welcomeMessage')
            return True
        except Exception as e:
            logging.error(f"Welcome message not visible: {e}")
            return False

    async def get_current_url(self):
        try:
            return self.page.url
        except Exception as e:
            logging.error(f"Error getting current URL: {e}")
            return None

async def run_login_test(username: str, password: str, url: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            await page.goto(url)
            login_page = LoginPage(page)
            await login_page.fill_username(username)
            await login_page.fill_password(password)
            await login_page.submit()
            
            if await login_page.is_welcome_visible():
                logging.info("Login successful!")
                logging.info(f"Current URL: {await login_page.get_current_url()}")
            else:
                logging.error("Login failed.")
        except Exception as e:
            logging.error(f"An error occurred during the login test: {e}")
        finally:
            await browser.close()

if __name__ == "__main__":
    username = 'testuser'
    password = 'password123'
    url = 'https://example.com/login'
    asyncio.run(run_login_test(username, password, url))