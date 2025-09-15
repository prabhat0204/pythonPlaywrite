package tests

import asyncio
import logging

async def wait_for_alert(page, timeout=10):
    end_time = asyncio.get_event_loop().time() + timeout
    while asyncio.get_event_loop().time() < end_time:
        if await is_alert_displayed(page):
            return True
        await asyncio.sleep(0.5)
    await handle_alert_not_present(page)

async def is_alert_displayed(page):
    try:
        return await page.evaluate("() => !!window.alert")
    except Exception:
        return False

async def handle_alert_not_present(page):
    logging.error(f"Alert was not present when expected on page: {page.url}")
    raise Exception("Alert not present")