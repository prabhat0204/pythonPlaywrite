from playwright.sync_api import sync_playwright
import unittest

class LoginTestSpec(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(headless=False)
        cls.context = cls.browser.new_context()
        cls.page = cls.context.new_page()

    @classmethod
    def tearDownClass(cls):
        cls.page.close()
        cls.context.close()
        cls.browser.close()
        cls.playwright.stop()

    def test_login(self):
        self.page.goto("https://example.com/login")
        self.page.fill("input[name='username']", "testuser")
        self.page.fill("input[name='password']", "password123")
        self.page.click("button[type='submit']")
        self.page.wait_for_selector("text=Welcome, testuser")
        assert self.page.is_visible("text=Welcome, testuser")

if __name__ == "__main__":
    unittest.main()