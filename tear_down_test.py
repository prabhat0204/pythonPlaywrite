from playwright.sync_api import sync_playwright

class TearDownTest:
    def setUp(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    def test_login(self):
        self.page.goto("https://example.com/login")
        self.page.fill("input[name='username']", "testuser")
        self.page.fill("input[name='password']", "password")
        self.page.click("button[type='submit']")
        assert self.page.url == "https://example.com/dashboard"

    def tearDown(self):
        self.page.close()
        self.context.close()
        self.browser.close()
        self.playwright.stop()

if __name__ == "__main__":
    test = TearDownTest()
    test.setUp()
    try:
        test.test_login()
    finally:
        test.tearDown()