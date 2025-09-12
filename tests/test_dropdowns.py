import pytest
from playwright.async_api import async_playwright, TimeoutError

@pytest.fixture(scope='function')
async def browser_context():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        yield page
        await context.close()
        await browser.close()

class DropdownPage:
    def __init__(self, page):
        self.page = page

    async def select_option(self, dropdown_selector, option_values):
        dropdown = self.page.locator(dropdown_selector)
        await dropdown.select_option(option_values)

    async def get_selected_options(self, dropdown_selector):
        return await self.page.evaluate(
            f"select => Array.from(document.querySelector('{dropdown_selector}').selectedOptions).map(option => option.value)",
            dropdown_selector
        )

@pytest.mark.parametrize("username, password", [("testuser", "password")])
async def test_multiple_selection(browser_context, username, password):
    page = browser_context
    await page.goto("https://example.com/login")

    # Perform login actions
    await page.fill("input[name='username']", username)
    await page.fill("input[name='password']", password)
    await page.click("button[type='submit']")

    # Wait for navigation and check if login was successful
    try:
        await page.wait_for_url("https://example.com/dashboard", timeout=5000)
    except TimeoutError:
        assert False, "Login failed or took too long."

    # Navigate to the dropdown page
    await page.goto("https://example.com/dropdown")

    # Ensure the dropdown is present before interacting
    dropdown = page.locator("select#multi-select")
    assert await dropdown.count() > 0, "Dropdown not found."

    # Interact with the dropdown
    await dropdown.select_option(["option1", "option2"])

    # Verify selections
    selected_options = await dropdown.evaluate("select => Array.from(select.selectedOptions).map(option => option.value)")
    assert "option1" in selected_options, "Option 1 was not selected."
    assert "option2" in selected_options, "Option 2 was not selected."

@pytest.mark.parametrize("username, password", [("testuser", "password")])
async def test_sorting_functionality(browser_context, username, password):
    page = browser_context
    await page.goto("https://example.com/login")

    # Perform login actions
    await page.fill("input[name='username']", username)
    await page.fill("input[name='password']", password)
    await page.click("button[type='submit']")

    # Wait for navigation and check if login was successful
    try:
        await page.wait_for_url("https://example.com/dashboard", timeout=5000)
    except TimeoutError:
        assert False, "Login failed or took too long."

    # Navigate to the sorting page
    await page.goto("https://example.com/sorting")

    # Ensure the sorting dropdown is present before interacting
    sort_dropdown = page.locator("select#sortDropdown")
    assert await sort_dropdown.count() > 0, "Sort dropdown not found."
    await sort_dropdown.select_option("sortOption")

    # Verify sorting
    sorted_items = await page.query_selector_all(".item")
    assert await sorted_items[0].inner_text() == "Expected First Item"