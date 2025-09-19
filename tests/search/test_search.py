from playwright.sync_api import sync_playwright

def run_search_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        try:
            # Navigate to the search page
            page.goto("https://example.com/search")

            # Locate the search input field and perform search
            search_input = page.locator("input[name='search']")
            search_input.fill("")  # Clear any pre-existing text
            search_input.fill("test query")  # Input the search query
            search_input.press("Enter")  # Trigger the search

            # Wait for search results to load
            page.wait_for_selector(".search-results", timeout=5000)

            # Validate search results
            results_container = page.locator(".search-results")
            assert results_container.count() > 0, "No search results found."

            # Check for specific expected result
            expected_result = results_container.locator("text='Expected Result'")
            assert expected_result.count() > 0, "Expected result not found."

        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            # Close the browser
            context.close()
            browser.close()

if __name__ == "__main__":
    run_search_test()