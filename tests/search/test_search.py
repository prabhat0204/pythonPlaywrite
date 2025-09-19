from playwright.sync_api import sync_playwright

def test_valid_search_input():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("URL_OF_SEARCH_PAGE")
        page.fill("SELECTOR_FOR_SEARCH_INPUT", "valid search term")
        page.click("SELECTOR_FOR_SEARCH_BUTTON")
        page.wait_for_selector("SELECTOR_FOR_SEARCH_RESULTS")
        assert page.is_visible("SELECTOR_FOR_SEARCH_RESULTS")
        browser.close()

def test_invalid_search_input():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("URL_OF_SEARCH_PAGE")
        page.fill("SELECTOR_FOR_SEARCH_INPUT", "invalid search term")
        page.click("SELECTOR_FOR_SEARCH_BUTTON")
        page.wait_for_selector("SELECTOR_FOR_ERROR_MESSAGE")
        assert page.is_visible("SELECTOR_FOR_ERROR_MESSAGE")
        browser.close()

def test_empty_search_input():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("URL_OF_SEARCH_PAGE")
        page.click("SELECTOR_FOR_SEARCH_BUTTON")
        page.wait_for_selector("SELECTOR_FOR_ERROR_MESSAGE")
        assert page.is_visible("SELECTOR_FOR_ERROR_MESSAGE")
        browser.close()

if __name__ == "__main__":
    test_valid_search_input()
    test_invalid_search_input()
    test_empty_search_input()