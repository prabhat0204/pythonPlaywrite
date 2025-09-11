import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="module")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_title_verification(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    assert await page.title() == "Expected Title"
    await page.close()

@pytest.mark.asyncio
async def test_form_attributes(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    form = page.locator("form#login")
    assert await form.get_attribute("method") == "POST"
    await page.close()

@pytest.mark.asyncio
async def test_login_button_css_attributes(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    button = page.locator("button#login-button")
    css_value = await button.evaluate("el => getComputedStyle(el).backgroundColor")
    assert css_value == "rgb(0, 123, 255)"  # Example expected value
    await page.close()

@pytest.mark.asyncio
async def test_valid_login(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    await page.fill("input#username", "valid_user")
    await page.fill("input#password", "valid_password")
    await page.click("button#login-button")
    await page.wait_for_navigation()
    assert await page.url() == "https://example.com/dashboard"
    await page.close()

@pytest.mark.asyncio
async def test_invalid_login(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    await page.fill("input#username", "invalid_user")
    await page.fill("input#password", "invalid_password")
    await page.click("button#login-button")
    error_message = await page.locator("div#error").inner_text()
    assert error_message == "Invalid credentials"
    await page.close()

@pytest.mark.asyncio
async def test_alert_handling(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    await page.click("button#trigger-alert")
    await page.wait_for_event("dialog")
    dialog = await page.wait_for_event("dialog")
    assert dialog.message() == "Expected alert message"
    await dialog.accept()
    await page.close()

@pytest.mark.asyncio
async def test_dropdown_selection(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    await page.select_option("select#dropdown", "option_value")
    selected_value = await page.locator("select#dropdown").input_value()
    assert selected_value == "option_value"
    await page.close()

@pytest.mark.asyncio
async def test_multiple_windows(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    new_page = await browser_context.new_page()
    await new_page.goto("https://example.com/another-page")
    assert await new_page.title() == "Another Page Title"
    await new_page.close()
    await page.close()

@pytest.mark.asyncio
async def test_drag_and_drop(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/drag-drop")
    source = page.locator("#drag-source")
    target = page.locator("#drop-target")
    await source.drag_to(target)
    assert await target.inner_text() == "Dropped!"
    await page.close()

@pytest.mark.asyncio
async def test_hover_action(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    button = page.locator("button#hover-button")
    await button.hover()
    tooltip_text = await page.locator("div.tooltip").inner_text()
    assert tooltip_text == "Expected tooltip text"
    await page.close()