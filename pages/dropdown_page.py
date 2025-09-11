from playwright.sync_api import Page

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page

    def select_multiple_options(self, options):
        for option in options:
            self.page.select_option('select#dropdown', option)

    def allows_multiple_selection(self):
        multiple_attribute = self.page.evaluate(
            "document.querySelector('select#dropdown').hasAttribute('multiple')"
        )
        return multiple_attribute

    def setup(self):
        # Setup code if needed
        pass

    def teardown(self):
        # Teardown code if needed
        pass