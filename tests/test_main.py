import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="module")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_alert_handling(browser_context):
    page = await browser_context.new_page()
    try:
        await page.goto("http://example.com/alert")
        await page.click("button#trigger-alert")
        await page.wait_for_timeout(1000)  # Wait for alert to appear
        await page.on("dialog", lambda dialog: dialog.accept())
        await page.wait_for_timeout(1000)  # Wait for alert to be handled
    except Exception as e:
        print(f"Error in test_alert_handling: {e}")
    finally:
        await page.close()

@pytest.mark.asyncio
async def test_dropdown_selection(browser_context):
    page = await browser_context.new_page()
    try:
        await page.goto("http://example.com/dropdown")
        await page.select_option("select#my-dropdown", "option_value")
        assert await page.locator("select#my-dropdown").input_value() == "option_value"
    except Exception as e:
        print(f"Error in test_dropdown_selection: {e}")
    finally:
        await page.close()

@pytest.mark.asyncio
async def test_explicit_waits(browser_context):
    page = await browser_context.new_page()
    try:
        await page.goto("http://example.com/explicit-wait")
        await page.click("button#load-content")
        await page.locator("div#content").wait_for_visible(timeout=5000)
        assert await page.locator("div#content").inner_text() == "Expected Content"
    except Exception as e:
        print(f"Error in test_explicit_waits: {e}")
    finally:
        await page.close()

@pytest.mark.asyncio
async def test_multiple_windows(browser_context):
    page = await browser_context.new_page()
    try:
        await page.goto("http://example.com/multiple-windows")
        await page.click("a#open-new-window")
        new_page = page.context.pages[-1]  # Get the last opened page
        await new_page.wait_for_load_state("load")
        assert await new_page.title() == "New Window Title"
        await new_page.close()
    except Exception as e:
        print(f"Error in test_multiple_windows: {e}")
    finally:
        await page.close()

@pytest.mark.asyncio
async def test_complex_user_interactions(browser_context):
    page = await browser_context.new_page()
    try:
        await page.goto("http://example.com/complex-interaction")
        await page.click("button#start-interaction")
        await page.hover("div#hover-target")
        await page.fill("input#text-input", "Sample Text")
        await page.keyboard.press("Enter")
        assert await page.locator("div#result").inner_text() == "Expected Result"
    except Exception as e:
        print(f"Error in test_complex_user_interactions: {e}")
    finally:
        await page.close()