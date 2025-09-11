from playwright.async_api import async_playwright

async def login(page, username: str, password: str):
    await page.fill("input[name='username']", username)
    await page.fill("input[name='password']", password)
    await page.click("button[type='submit']")

async def log_message(message: str):
    print(message)

async def handle_error(error: Exception):
    print(f"Error occurred: {error}")

async def wait_for_element(page, selector: str, timeout: int = 30000):
    await page.wait_for_selector(selector, timeout=timeout)

async def wait_for_element_visible(page, selector: str):
    await wait_for_element(page, selector)
    is_visible = await page.is_visible(selector)
    assert is_visible, f"Element {selector} is not visible"

async def wait_for_element_clickable(page, selector: str):
    await wait_for_element(page, selector)
    is_enabled = await page.is_enabled(selector)
    assert is_enabled, f"Element {selector} is not clickable"

async def handle_alert(page):
    await page.on("dialog", lambda dialog: dialog.accept())

async def select_dropdown_option(page, selector: str, option_value: str):
    await page.select_option(selector, option_value)

async def navigate_to_page(page, url: str):
    await page.goto(url)

async def assert_element_visible(page, selector: str):
    is_visible = await page.is_visible(selector)
    assert is_visible, f"Element {selector} is not visible"

async def extract_prices(page):
    prices = await page.query_selector_all(".product-price")
    return [float(await price.inner_text()) for price in prices]

async def setup_browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        return browser, p

async def teardown_browser(browser, p):
    await browser.close()
    await p.stop()