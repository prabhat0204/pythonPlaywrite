package tests

import asyncio
import logging

class Teardown:
    def __init__(self, browser):
        self.browser = browser

    async def teardown(self):
        if self.browser is not None and hasattr(self.browser, 'close'):
            try:
                await self.browser.close()
            except Exception as e:
                logging.error(f"Error closing browser: {e}")