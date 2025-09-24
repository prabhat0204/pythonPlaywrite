import pytest
from playwright.sync_api import sync_playwright

def test_search_functionality():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # Navigate to the search page
        page.goto("https://example.com/search")
        
        # Test empty input
        page.fill("input[name='search']", "")
        page.click("button[type='submit']")
        page.wait_for_selector(".no-results-message")
        assert page.is_visible(".no-results-message"), "No results message not displayed for empty input."
        
        # Input valid search query
        page.fill("input[name='search']", "test query")
        page.click("button[type='submit']")
        
        # Wait for results to load
        page.wait_for_selector(".search-results")
        
        # Validate search results
        results = page.query_selector_all(".search-result")
        assert len(results) > 0, "No results found for the query."
        
        # Interact with the first search result
        page.click(".search-result:first-child")
        
        # Validate navigation to the correct page
        assert page.url == "https://example.com/result-page", "Navigation to result page failed."
        
        # Handle search filters
        page.click(".filter-button")
        page.click(".filter-option")
        
        # Validate updated results
        page.wait_for_selector(".search-results")
        updated_results = page.query_selector_all(".search-result")
        assert len(updated_results) > 0, "No results found after applying filters."
        
        # Handle no results found scenario
        page.fill("input[name='search']", "nonexistent query")
        page.click("button[type='submit']")
        page.wait_for_selector(".no-results-message")
        assert page.is_visible(".no-results-message"), "No results message not displayed for nonexistent query."
        
        browser.close()