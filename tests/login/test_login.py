import pytest
from playwright.async_api import async_playwright

@pytest.fixture(scope="function")
async def browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_valid_login(browser):
    try:
        await browser.goto("https://example.com/login")
        await browser.fill("#username", "valid_user")
        await browser.fill("#password", "valid_password")
        await browser.click("#login_button")
        assert await browser.is_visible("#welcome_message")
    except Exception as e:
        pytest.fail(f"Test failed due to error: {e}")

@pytest.mark.asyncio
async def test_invalid_login(browser):
    try:
        await browser.goto("https://example.com/login")
        await browser.fill("#username", "invalid_user")
        await browser.fill("#password", "invalid_password")
        await browser.click("#login_button")
        error_message = await browser.locator("#error_message").text_content()
        assert error_message == "Invalid username or password."
    except Exception as e:
        pytest.fail(f"Test failed due to error: {e}")

@pytest.mark.asyncio
async def test_alert_handling(browser):
    try:
        await browser.goto("https://example.com/alert")
        browser.on("dialog", lambda dialog: dialog.accept())
        await browser.click("#trigger_alert")
        assert await browser.is_visible("#alert_handled_message")
    except Exception as e:
        pytest.fail(f"Test failed due to error: {e}")

@pytest.mark.asyncio
async def test_dropdown_selection(browser):
    try:
        await browser.goto("https://example.com/dropdown")
        await browser.select_option("#dropdown_id", value="option_value")
        selected_option = await browser.locator("#dropdown_id").input_value()
        assert selected_option == "option_value"
    except Exception as e:
        pytest.fail(f"Test failed due to error: {e}")

@pytest.mark.asyncio
async def test_multiple_windows(browser):
    try:
        await browser.goto("https://example.com")
        await browser.click("#open_new_tab")
        new_page = await browser.wait_for_event("popup")
        await new_page.goto("https://example.com/new_tab")
        assert await new_page.is_visible("#new_tab_content")
    except Exception as e:
        pytest.fail(f"Test failed due to error: {e}")

@pytest.mark.asyncio
async def test_hover_action(browser):
    try:
        await browser.goto("https://example.com/hover")
        await browser.hover("#hover_element")
        assert await browser.is_visible("#hover_message")
    except Exception as e:
        pytest.fail(f"Test failed due to error: {e}")

@pytest.mark.asyncio
async def test_keyboard_action(browser):
    try:
        await browser.goto("https://example.com/keyboard")
        await browser.keyboard.type("Playwright Test")
        await browser.keyboard.press("Enter")
        assert await browser.is_visible("#keyboard_result")
    except Exception as e:
        pytest.fail(f"Test failed due to error: {e}")

@pytest.mark.asyncio
async def test_xpath_locator(browser):
    try:
        await browser.goto("https://example.com/xpath")
        await browser.locator("//button[@id='xpath_button']").click()
        assert await browser.is_visible("#xpath_result")
    except Exception as e:
        pytest.fail(f"Test failed due to error: {e}")