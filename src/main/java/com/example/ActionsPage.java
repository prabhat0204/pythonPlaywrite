from playwright.sync_api import sync_playwright, TimeoutError

class ActionsPage:
    def __init__(self, browser):
        self.browser = browser
        self.page = browser.new_page()

    def navigate_to(self, url):
        try:
            self.page.goto(url)
        except TimeoutError:
            print(f"Failed to navigate to {url}")

    def drag_and_drop(self, source_selector, target_selector):
        try:
            source = self.page.locator(source_selector)
            target = self.page.locator(target_selector)
            if source.count() > 0 and target.count() > 0:
                source.drag_to(target)
            else:
                print(f"Source or target element not found: {source_selector}, {target_selector}")
        except Exception as e:
            print(f"Drag and drop failed: {e}")

    def hover(self, selector):
        try:
            element = self.page.locator(selector)
            if element.count() > 0:
                element.hover()
            else:
                print(f"Element not found for hover: {selector}")
        except Exception as e:
            print(f"Hover action failed: {e}")

    def keyboard_interaction(self, selector, text):
        try:
            element = self.page.locator(selector)
            if element.count() > 0:
                element.click()
                self.page.keyboard.type(text)
            else:
                print(f"Element not found for keyboard interaction: {selector}")
        except Exception as e:
            print(f"Keyboard interaction failed: {e}")

    def close(self):
        self.page.close()

def run_playwright():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        actions_page = ActionsPage(browser)
        actions_page.navigate_to("https://example.com")
        actions_page.hover("#hover-element")
        actions_page.drag_and_drop("#source-element", "#target-element")
        actions_page.keyboard_interaction("#input-field", "Hello, Playwright!")
        actions_page.close()
        browser.close()

if __name__ == "__main__":
    run_playwright()