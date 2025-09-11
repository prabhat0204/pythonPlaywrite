import pytest
from playwright.async_api import async_playwright, Page

@pytest.fixture(scope="session")
async def browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        yield browser
        await browser.close()

@pytest.fixture(scope="function")
async def page(browser):
    context = await browser.new_context()
    page = await context.new_page()
    yield page
    await context.close()

@pytest.fixture(scope="function")
async def setup_alerts(page: Page):
    # Example of handling alerts
    page.on("dialog", lambda dialog: dialog.accept())
    yield page

@pytest.fixture(scope="function")
async def setup_dropdowns(page: Page):
    # Example of handling dropdowns
    yield page

@pytest.fixture(scope="function")
async def setup_windows(page: Page):
    # Example of handling multiple windows/tabs
    page.on("popup", lambda popup: popup.bring_to_front())
    yield page

@pytest.fixture(scope="function")
async def setup_waits(page: Page):
    # Example of explicit waits
    async def wait_for_selector(selector: str):
        await page.wait_for_selector(selector)
    yield wait_for_selector

@pytest.fixture(scope="function")
async def setup_interactions(page: Page):
    # Example of complex user interactions
    async def click_and_type(selector: str, text: str):
        await page.click(selector)
        await page.fill(selector, text)
    yield click_and_type

@pytest.fixture(scope="function")
async def setup_assertions(page: Page):
    # Example of assertions
    async def assert_text(selector: str, expected_text: str):
        actual_text = await page.locator(selector).inner_text()
        assert actual_text == expected_text, f"Expected '{expected_text}', but got '{actual_text}'"
    yield assert_text