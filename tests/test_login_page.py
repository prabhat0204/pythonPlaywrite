import pytest
from playwright.async_api import async_playwright, expect

@pytest.fixture(scope="module")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.fixture
async def page(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/login")
    yield page
    await page.close()

async def test_title(page):
    await expect(page).to_have_title("Login Page")

async def test_form_attributes(page):
    username_input = page.locator("input[name='username']")
    password_input = page.locator("input[name='password']")
    await expect(username_input).to_be_visible()
    await expect(password_input).to_be_visible()

async def test_css_properties(page):
    login_button = page.locator("button[type='submit']")
    background_color = await login_button.evaluate("el => getComputedStyle(el).backgroundColor")
    assert background_color == "rgb(0, 123, 255)"

async def test_valid_login(page):
    await page.fill("input[name='username']", "valid_user")
    await page.fill("input[name='password']", "valid_password")
    await page.click("button[type='submit']")
    await expect(page).to_have_url("https://example.com/dashboard")

async def test_invalid_login(page):
    await page.fill("input[name='username']", "invalid_user")
    await page.fill("input[name='password']", "invalid_password")
    await page.click("button[type='submit']")
    error_message = page.locator(".error-message")
    await expect(error_message).to_have_text("Invalid credentials")

async def test_alert_handling(page):
    await page.evaluate("() => alert('Test Alert')")
    await page.on("dialog", lambda dialog: dialog.accept())

async def test_dropdown_selection(page):
    await page.select_option("select[name='options']", "option_value")
    selected_value = await page.locator("select[name='options']").input_value()
    assert selected_value == "option_value"

async def test_multiple_windows(page):
    new_page = await page.context.new_page()
    await new_page.goto("https://example.com/another_page")
    await expect(new_page).to_have_title("Another Page")
    await new_page.close()