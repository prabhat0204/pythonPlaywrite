from playwright.sync_api import sync_playwright, Page, Locator

class PlaywrightTest:
    def __init__(self):
        self.browser = None
        self.context = None
        self.page = None

    def setup(self):
        self.browser = sync_playwright().start().chromium.launch()
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    def run_test(self):
        try:
            self.page.goto("https://example.com")
            self.page.fill("input[name='q']", "Playwright")
            self.page.click("input[type='submit']")
            self.page.wait_for_selector("h1")
            assert self.page.is_visible("h1")
        except Exception as e:
            print(f"An error occurred: {e}")
        finally:
            self.teardown()

    def teardown(self):
        if self.page:
            self.page.close()
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()

if __name__ == "__main__":
    test = PlaywrightTest()
    test.setup()
    test.run_test()