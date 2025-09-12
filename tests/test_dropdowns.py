import pytest
from playwright.async_api import async_playwright, TimeoutError

@pytest.fixture(scope='session')
async def browser():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        yield browser
        await browser.close()

@pytest.fixture
async def page(browser):
    page = await browser.new_page()
    yield page
    await page.close()

@pytest.mark.asyncio
async def test_multiple_selection(page):
    await page.goto("https://example.com/login")

    # Perform login actions
    await page.fill("input[name='username']", "testuser")
    await page.fill("input[name='password']", "password")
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

@pytest.mark.asyncio
async def test_sorting_functionality(page):
    await page.goto("https://example.com/sorting")

    # Interact with the dropdown for sorting
    sort_dropdown = page.locator("select#sortDropdown")
    assert await sort_dropdown.count() > 0, "Sort dropdown not found."
    await sort_dropdown.select_option("sortOption")

    # Verify sorting
    sorted_items = await page.query_selector_all(".item")
    assert await sorted_items[0].inner_text() == "Expected First Item"