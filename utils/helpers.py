import logging
from playwright.async_api import async_playwright

class Helper:
    @staticmethod
    async def setup_playwright():
        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(headless=False)
        context = await browser.new_context()
        return playwright, browser, context

    @staticmethod
    async def teardown_playwright(playwright, browser, context):
        await context.close()
        await browser.close()
        await playwright.stop()

    @staticmethod
    def log_error(message):
        logging.error(f"Error: {message}")

    @staticmethod
    async def wait_for_element(locator, timeout=5000):
        try:
            await locator.wait_for(timeout=timeout)
        except Exception as e:
            Helper.log_error(f"Element not found: {e}")

    @staticmethod
    async def handle_alert(page):
        try:
            await page.on("dialog", lambda dialog: dialog.accept())
        except Exception as e:
            Helper.log_error(f"Failed to handle alert: {e}")

    @staticmethod
    async def select_dropdown(locator, value):
        try:
            await locator.select_option(value)
        except Exception as e:
            Helper.log_error(f"Failed to select dropdown value '{value}': {e}")

    @staticmethod
    async def perform_complex_interaction(page, selector):
        try:
            element = page.locator(selector)
            await element.click()
            await element.hover()
            await element.fill("Sample text")
        except Exception as e:
            Helper.log_error(f"Failed to perform complex interaction: {e}")

    @staticmethod
    async def switch_to_new_window(page):
        try:
            await page.on("popup", lambda popup: popup.bring_to_front())
        except Exception as e:
            Helper.log_error(f"Failed to switch to new window: {e}")

    @staticmethod
    async def manage_test_data(data):
        # Implement logic to manage test data
        logging.info(f"Managing test data: {data}")

    @staticmethod
    def log_error_with_context(message, context):
        logging.error(f"Error in {context}: {message}")