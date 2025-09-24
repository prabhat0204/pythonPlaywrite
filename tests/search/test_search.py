import pytest
from playwright.sync_api import sync_playwright

class TestSearchFunctionality:

    @pytest.fixture(scope="function")
    def setup(self):
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto("https://example.com/search")
            yield page
            browser.close()

    def test_empty_input(self, setup):
        page = setup
        page.fill("input[name='search']", "")
        page.click("button[type='submit']")
        page.wait_for_selector(".no-results-message")
        assert page.is_visible(".no-results-message"), "No results message not displayed for empty input."

    def test_valid_search_query(self, setup):
        page = setup
        page.fill("input[name='search']", "test query")
        page.click("button[type='submit']")
        page.wait_for_selector(".search-results")
        
        results = page.query_selector_all(".search-result")
        assert len(results) > 0, "No results found for the query."

    def test_interact_with_first_result(self, setup):
        page = setup
        page.fill("input[name='search']", "test query")
        page.click("button[type='submit']")
        page.wait_for_selector(".search-results")
        
        page.click(".search-result:first-child")
        assert page.url == "https://example.com/result-page", "Navigation to result page failed."

    def test_handle_search_filters(self, setup):
        page = setup
        page.fill("input[name='search']", "test query")
        page.click("button[type='submit']")
        page.wait_for_selector(".search-results")
        
        page.click(".filter-button")
        page.click(".filter-option")
        page.wait_for_selector(".search-results")
        
        updated_results = page.query_selector_all(".search-result")
        assert len(updated_results) > 0, "No results found after applying filters."

    def test_no_results_found(self, setup):
        page = setup
        page.fill("input[name='search']", "nonexistent query")
        page.click("button[type='submit']")
        page.wait_for_selector(".no-results-message")
        assert page.is_visible(".no-results-message"), "No results message not displayed for nonexistent query."