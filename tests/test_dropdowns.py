package tests

from playwright.sync_api import sync_playwright
import pytest

class TestDropdowns:
    def setup_method(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.page.set_viewport_size({"width": 1920, "height": 1080})
        self.page.goto("http://example.com/inventory")
        self.page.wait_for_load_state("networkidle")

    def teardown_method(self):
        self.context.close()
        self.browser.close()
        self.playwright.stop()

    def login(self):
        self.page.fill("input[name='username']", "testuser")
        self.page.fill("input[name='password']", "password")
        self.page.click("button[type='submit']")
        self.page.wait_for_load_state("networkidle")

    def test_sort_dropdown(self):
        self.login()
        self.page.select_option("select#sort", "z-a")
        selected_value = self.page.locator("select#sort").input_value()
        assert selected_value == "z-a"

    def test_multiple_selection(self):
        self.login()
        self.page.select_option("select#multi-select", ["option1", "option2"])
        selected_options = self.page.evaluate("() => Array.from(document.querySelectorAll('select#multi-select option:checked')).map(option => option.value)")
        assert "option1" in selected_options
        assert "option2" in selected_options
        self.page.select_option("select#single-select", "option1")
        single_selected_value = self.page.locator("select#single-select").input_value()
        assert single_selected_value == "option1"

    def test_product_sort_high_to_low(self):
        self.login()
        self.page.select_option("select#sort", "hilo")
        prices = self.page.evaluate("() => Array.from(document.querySelectorAll('.product-price')).map(price => parseFloat(price.textContent.replace('$', '')))")
        assert prices == sorted(prices, reverse=True)

    def test_product_sort_low_to_high(self):
        self.login()
        self.page.select_option("select#sort", "lohi")
        prices = self.page.evaluate("() => Array.from(document.querySelectorAll('.product-price')).map(price => parseFloat(price.textContent.replace('$', '')))")
        assert prices == sorted(prices)