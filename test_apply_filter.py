from playwright.sync_api import sync_playwright
import pytest

def test_search_filter_application():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Open the URL
            page.goto("http://example.com")  # Replace with the actual URL
            
            # Apply the search filter
            page.fill("input[name='search']", "filter_value")  # Replace with the actual input selector and value
            page.click("button[type='submit']")  # Replace with the actual button selector
            
            # Verify the filtered results
            results = page.query_selector_all(".result")  # Replace with the actual result selector
            assert len(results) > 0, "No results found after applying the filter"
            
            for result in results:
                assert "filter_value" in result.inner_text(), "Filtered result does not contain the filter value"
        
        except Exception as e:
            print(f"An error occurred: {e}")
        
        finally:
            # Cleanup
            context.close()
            browser.close()