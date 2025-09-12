import pytest
from playwright.async_api import async_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")
        self.error_message = page.locator(".error-message")
        self.dashboard_element = page.locator("selector-for-dashboard-element")

    async def navigate(self, url):
        await self.page.goto(url)

    async def fill_username(self, username):
        await self.username_input.fill(username)

    async def fill_password(self, password):
        await self.password_input.fill(password)

    async def click_login(self):
        await self.login_button.click()

    async def get_error_message(self):
        return await self.error_message.inner_text()

    async def get_css_property(self, selector, property_name):
        return await self.page.locator(selector).evaluate(f"el => getComputedStyle(el).getPropertyValue('{property_name}')")

@pytest.fixture(scope="function")
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        yield context
        await context.close()
        await browser.close()

@pytest.mark.asyncio
async def test_successful_login(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    
    await login_page.navigate("https://example.com/login")
    await login_page.fill_username("valid_user")
    await login_page.fill_password("valid_password")
    await login_page.click_login()
    
    await page.wait_for_selector("selector-for-dashboard-element", timeout=5000)
    assert page.url == "https://example.com/dashboard"
    assert await page.locator("h1").text_content() == "Welcome to the Dashboard"
    await page.close()

@pytest.mark.asyncio
async def test_unsuccessful_login(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    
    await login_page.navigate("https://example.com/login")
    await login_page.fill_username("invalid_user")
    await login_page.fill_password("invalid_password")
    await login_page.click_login()
    
    await page.wait_for_selector(".error-message", timeout=5000)
    error_message = await login_page.get_error_message()
    assert error_message == "Invalid username or password."
    await page.close()

@pytest.mark.asyncio
async def test_login_page_title(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    
    await login_page.navigate("https://example.com/login")
    assert await page.title() == "Login - Example"
    await page.close()

@pytest.mark.asyncio
async def test_login_button_css_properties(browser_context):
    page = await browser_context.new_page()
    login_page = LoginPage(page)
    
    await login_page.navigate("https://example.com/login")
    button_color = await login_page.get_css_property("button[type='submit']", "color")
    assert button_color == "rgb(255, 255, 255)"  # Example expected value
    button_background_color = await login_page.get_css_property("button[type='submit']", "background-color")
    assert button_background_color == "rgb(0, 123, 255)"  # Example expected value
    await page.close()

@pytest.mark.asyncio
async def test_product_sort_hilo(browser_context):
    page = await browser_context.new_page()
    await page.goto("https://example.com/products")
    await page.select_option("select#sort", "price_high_to_low")
    
    # Verify the order of product prices
    prices = await page.locator(".product-price").all_inner_texts()
    assert prices == sorted(prices, reverse=True)  # Assuming prices are in string format
    await page.close()