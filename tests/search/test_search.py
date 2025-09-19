from playwright.sync_api import sync_playwright

def test_search_functionality(page):
    page.goto("http://example.com/search")
    search_input = page.locator("input[name='search']")
    search_input.fill("test search")
    search_input.press("Enter")
    page.wait_for_selector(".search-results")
    
    results = page.locator(".search-results .result-item")
    assert results.count() > 0, "No search results found"
    assert results.locator("text='Expected Result'").count() > 0, "Expected result not found"

def test_search_with_dropdown(page):
    page.goto("http://example.com/search")
    dropdown = page.locator("select[name='category']")
    dropdown.select_option("category1")
    search_input = page.locator("input[name='search']")
    search_input.fill("test search")
    search_input.press("Enter")
    page.wait_for_selector(".search-results")
    
    results = page.locator(".search-results .result-item")
    assert results.count() > 0, "No search results found for selected category"

def test_alert_handling(page):
    page.goto("http://example.com/search")
    page.locator("button#trigger-alert").click()
    page.wait_for_timeout(1000)  # Wait for alert to appear
    alert = page.context.wait_for_event("dialog")
    assert alert.message == "Expected alert message"
    alert.dismiss()

def test_multiple_windows_handling(page):
    page.goto("http://example.com/search")
    page.locator("a#open-new-tab").click()
    page.wait_for_timeout(1000)  # Wait for new tab to open
    page.context.pages[1].bring_to_front()
    assert page.context.pages[1].url == "http://example.com/new-tab"
    page.context.pages[1].close()

def test_user_actions(page):
    page.goto("http://example.com/search")
    results = page.locator(".search-results .result-item")
    results.first.hover()
    assert results.first.locator(".hover-info").is_visible(), "Hover info not visible"

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        test_search_functionality(page)
        test_search_with_dropdown(page)
        test_alert_handling(page)
        test_multiple_windows_handling(page)
        test_user_actions(page)
        
        context.close()
        browser.close()

if __name__ == "__main__":
    run_tests()