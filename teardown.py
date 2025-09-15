package teardown

import logging
from playwright.async_api import Browser

class Teardown:
    def __init__(self, browser: Browser):
        self.browser = browser

    async def teardown(self):
        if self.browser is not None:
            try:
                await self.browser.close()
            except Exception as e:
                logging.error(f"Error closing browser: {e}")