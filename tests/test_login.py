import pytest
from playwright.async_api import async_playwright

@pytest.mark.asyncio
async def test_title():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('http://example.com/login')
        assert await page.title() == 'Expected Title'
        await browser.close()

@pytest.mark.asyncio
async def test_login_form_attributes():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('http://example.com/login')
        username_input = await page.query_selector('input[name="username"]')
        password_input = await page.query_selector('input[name="password"]')
        assert username_input is not None
        assert password_input is not None
        await browser.close()

@pytest.mark.asyncio
async def test_login_button_css():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('http://example.com/login')
        login_button = await page.query_selector('button[type="submit"]')
        css_properties = await login_button.evaluate('element => getComputedStyle(element)')
        assert css_properties['backgroundColor'] == 'expectedColor'  # Specify the expected color
        await browser.close()

@pytest.mark.asyncio
async def test_valid_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('http://example.com/login')
        await page.fill('input[name="username"]', 'validUser')
        await page.fill('input[name="password"]', 'validPassword')
        await page.click('button[type="submit"]')
        await page.wait_for_selector('selector_for_success_message', timeout=5000)  # Explicit wait
        success_message = await page.inner_text('selector_for_success_message')
        assert success_message == 'Login successful'
        await browser.close()

@pytest.mark.asyncio
async def test_invalid_login():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('http://example.com/login')
        await page.fill('input[name="username"]', 'invalidUser')
        await page.fill('input[name="password"]', 'invalidPassword')
        await page.click('button[type="submit"]')
        await page.wait_for_selector('selector_for_error_message', timeout=5000)  # Explicit wait
        error_message = await page.inner_text('selector_for_error_message')
        assert error_message == 'Invalid credentials'
        await browser.close()