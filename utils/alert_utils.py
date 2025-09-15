package utils

import asyncio
from playwright.async_api import Page, TimeoutError

async def wait_for_alert_to_be_present(page: Page, timeout: int = 5000) -> bool:
    try:
        await page.wait_for_function("() => !!window.alert", timeout=timeout)
        return True
    except TimeoutError:
        return False

async def is_alert_present(page: Page) -> bool:
    return await page.evaluate("() => !!window.alert")

def handle_alert_not_present() -> None:
    raise Exception("Alert not present")