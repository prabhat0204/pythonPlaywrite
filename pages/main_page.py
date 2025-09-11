from playwright.sync_api import sync_playwright

class MainPage:
    def __init__(self, page):
        self.page = page

    def navigate_to(self, url):
        try:
            self.page.goto(url)
        except Exception as e:
            print(f"Error navigating to {url}: {e}")

    def get_title(self):
        return self.page.title()

    def click_element(self, selector):
        try:
            self.page.locator(selector).click()
        except Exception as e:
            print(f"Error clicking element {selector}: {e}")

    def fill_input(self, selector, value):
        try:
            self.page.locator(selector).fill(value)
        except Exception as e:
            print(f"Error filling input {selector} with value {value}: {e}")

    def get_text(self, selector):
        return self.page.locator(selector).inner_text()

    def wait_for_element(self, selector):
        try:
            self.page.locator(selector).wait_for()
        except Exception as e:
            print(f"Error waiting for element {selector}: {e}")

    def assert_element_visible(self, selector):
        assert self.page.locator(selector).is_visible(), f"Element {selector} is not visible"

    def handle_alert(self):
        try:
            alert = self.page.wait_for_event("dialog")
            alert.accept()
        except Exception as e:
            print(f"Error handling alert: {e}")

    def select_dropdown(self, selector, value):
        try:
            self.page.locator(selector).select_option(value)
        except Exception as e:
            print(f"Error selecting dropdown {selector} with value {value}: {e}")

    def switch_to_new_window(self):
        try:
            self.page.wait_for_event("popup")
        except Exception as e:
            print(f"Error switching to new window: {e}")

def run_playwright():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        
        main_page = MainPage(page)
        main_page.navigate_to("https://example.com")
        
        # Example usage
        main_page.assert_element_visible("h1")
        print(main_page.get_title())
        
        context.close()
        browser.close()

if __name__ == "__main__":
    run_playwright()