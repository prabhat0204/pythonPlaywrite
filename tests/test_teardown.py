package tests

import pytest
from playwright.sync_api import sync_playwright

class TestTeardown:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()
        self.context = self.browser.new_context()
        yield
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

    def test_example(self):
        page = self.context.new_page()
        page.goto("https://example.com")
        assert page.title() == "Example Domain"