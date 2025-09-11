from playwright.sync_api import Page

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page

    def select_single_option(self, selector: str, option: str):
        self.page.select_option(selector, option)

    def select_multiple_options(self, selector: str, options: list):
        for option in options:
            self.page.select_option(selector, option)

    def get_selected_value(self, selector: str) -> str:
        return self.page.locator(selector).input_value()

def test_select_single_option(page: Page):
    dropdown_page = DropdownPage(page)
    page.goto("URL_OF_THE_PAGE")
    dropdown_page.select_single_option("CSS_SELECTOR_FOR_DROPDOWN", "OPTION_VALUE")
    assert dropdown_page.get_selected_value("CSS_SELECTOR_FOR_DROPDOWN") == "OPTION_VALUE"

def test_select_multiple_options(page: Page):
    dropdown_page = DropdownPage(page)
    page.goto("URL_OF_THE_PAGE")
    dropdown_page.select_multiple_options("CSS_SELECTOR_FOR_MULTIPLE_DROPDOWN", ["OPTION1", "OPTION2"])
    selected_value = dropdown_page.get_selected_value("CSS_SELECTOR_FOR_MULTIPLE_DROPDOWN")
    assert selected_value in ["OPTION1", "OPTION2"]

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()
    try:
        test_select_single_option(page)
        test_select_multiple_options(page)
    finally:
        browser.close()

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as playwright:
        run(playwright)