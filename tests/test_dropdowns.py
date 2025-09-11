import pytest
from playwright.async_api import async_playwright
from utils.helpers import select_dropdown_option

@pytest.fixture(scope="module")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_single_selection(browser_context):
    page = browser_context
    await page.goto("URL_OF_THE_APPLICATION")
    await page.fill("input[name='username']", "test_user")
    await page.fill("input[name='password']", "test_password")
    await page.click("button[type='submit']")
    
    await select_dropdown_option(page, "dropdown_selector", "Expected Option")
    
    selected_value = await page.evaluate("() => document.querySelector('dropdown_selector').value")
    assert selected_value == "Expected Option", "The selected option does not match the expected value."

@pytest.mark.asyncio
async def test_multiple_selection(browser_context):
    page = browser_context
    await page.goto("URL_OF_THE_APPLICATION")
    await page.fill("input[name='username']", "test_user")
    await page.fill("input[name='password']", "test_password")
    await page.click("button[type='submit']")
    
    await select_dropdown_option(page, "multiple_dropdown_selector", "Option 1")
    await select_dropdown_option(page, "multiple_dropdown_selector", "Option 2")
    
    selected_values = await page.evaluate("() => Array.from(document.querySelectorAll('multiple_dropdown_selector option:checked')).map(option => option.value)")
    assert "Option 1" in selected_values and "Option 2" in selected_values, "The selected options do not match the expected values."