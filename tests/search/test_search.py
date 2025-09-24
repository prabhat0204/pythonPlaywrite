import asyncio
from playwright.async_api import async_playwright

async def test_search_functionality():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        # Navigate to the search page
        await page.goto("https://example.com/search")
        
        # Test empty input
        await page.fill("input[name='search']", "")
        await page.click("button[type='submit']")
        await page.wait_for_selector(".no-results-message")
        assert await page.is_visible(".no-results-message"), "No results message not displayed for empty input."
        
        # Input valid search query
        await page.fill("input[name='search']", "test query")
        await page.click("button[type='submit']")
        
        # Wait for results to load
        await page.wait_for_selector(".search-results")
        
        # Validate search results
        results = await page.query_selector_all(".search-result")
        assert len(results) > 0, "No results found for the query."
        
        # Interact with the first search result
        await page.click(".search-result:first-child")
        
        # Validate navigation to the correct page
        assert page.url == "https://example.com/result-page", "Navigation to result page failed."
        
        # Handle search filters
        await page.click(".filter-button")
        await page.click(".filter-option")
        
        # Validate updated results
        await page.wait_for_selector(".search-results")
        updated_results = await page.query_selector_all(".search-result")
        assert len(updated_results) > 0, "No results found after applying filters."
        
        # Handle no results found scenario
        await page.fill("input[name='search']", "nonexistent query")
        await page.click("button[type='submit']")
        await page.wait_for_selector(".no-results-message")
        assert await page.is_visible(".no-results-message"), "No results message not displayed for nonexistent query."
        
        await browser.close()

asyncio.run(test_search_functionality())