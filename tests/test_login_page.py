package tests

import asyncio
from playwright.async_api import async_playwright
import pytest

URL = "https://example.com"
EXPECTED_TITLE = "Swag Labs"
EXPECTED_PLACEHOLDERS = {
    "username": "Username",
    "password": "Password"
}
EXPECTED_CSS_ATTRIBUTES = {
    "background_color": "rgba(255, 0, 0, 1)",
    "font_family": "Arial"
}
EXPECTED_URL_AFTER_LOGIN = "https://example.com/dashboard"
VALID_CREDENTIALS = ("valid_user", "valid_password")
INVALID_CREDENTIALS = ("invalid_user", "invalid_password")
EXPECTED_ERROR_MESSAGE = "Invalid username or password"

@pytest.fixture(scope='function')
async def setup():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto(URL)
        await page.set_viewport_size({"width": 1024, "height": 768})
        yield page
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_title(setup):
    page = setup
    try:
        assert await page.title() == EXPECTED_TITLE
    except Exception as e:
        pytest.fail(f"Error in test_title: {e}")

@pytest.mark.asyncio
async def test_basic_login_form(setup):
    page = setup
    try:
        username_input = await page.query_selector("input[name='username']")
        password_input = await page.query_selector("input[name='password']")
        login_button = await page.query_selector("button[type='submit']")
        
        assert username_input is not None
        assert password_input is not None
        assert await username_input.get_attribute("placeholder") == EXPECTED_PLACEHOLDERS["username"]
        assert await password_input.get_attribute("placeholder") == EXPECTED_PLACEHOLDERS["password"]
        assert login_button is not None
    except Exception as e:
        pytest.fail(f"Error in test_basic_login_form: {e}")

@pytest.mark.asyncio
async def test_login_button_css_attributes(setup):
    page = setup
    try:
        login_button = await page.query_selector("button[type='submit']")
        background_color = await page.evaluate("getComputedStyle(arguments[0]).backgroundColor", login_button)
        font_family = await page.evaluate("getComputedStyle(arguments[0]).fontFamily", login_button)
        
        assert background_color == EXPECTED_CSS_ATTRIBUTES["background_color"]
        assert font_family == EXPECTED_CSS_ATTRIBUTES["font_family"]
    except Exception as e:
        pytest.fail(f"Error in test_login_button_css_attributes: {e}")

@pytest.mark.asyncio
async def test_valid_login(setup):
    page = setup
    try:
        await page.fill("input[name='username']", VALID_CREDENTIALS[0])
        await page.fill("input[name='password']", VALID_CREDENTIALS[1])
        await page.click("button[type='submit']")
        await page.wait_for_navigation()
        
        assert page.url == EXPECTED_URL_AFTER_LOGIN
    except Exception as e:
        pytest.fail(f"Error in test_valid_login: {e}")

@pytest.mark.asyncio
async def test_invalid_login(setup):
    page = setup
    try:
        await page.fill("input[name='username']", INVALID_CREDENTIALS[0])
        await page.fill("input[name='password']", INVALID_CREDENTIALS[1])
        await page.click("button[type='submit']")
        
        error_message = await page.query_selector(".error-message")
        assert error_message is not None
        assert await error_message.inner_text() == EXPECTED_ERROR_MESSAGE
    except Exception as e:
        pytest.fail(f"Error in test_invalid_login: {e}")