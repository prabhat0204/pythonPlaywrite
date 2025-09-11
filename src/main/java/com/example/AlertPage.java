from playwright.sync_api import Page

class AlertPage:
    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(30000)  # Set implicit wait timeout

    def trigger_alert(self):
        self.page.evaluate("() => alert('Test Alert')")

    def accept_alert(self):
        self.page.on("dialog", lambda dialog: dialog.accept())

    def dismiss_alert(self):
        self.page.on("dialog", lambda dialog: dialog.dismiss())

    def verify_alert_message(self, expected_message):
        self.page.on("dialog", lambda dialog: assert dialog.message == expected_message)

    def select_dropdown_option(self, selector, option_value):
        self.page.select_option(selector, option_value)

    def click_element(self, selector):
        self.page.wait_for_selector(selector)
        self.page.click(selector)

    def hover_element(self, selector):
        self.page.wait_for_selector(selector)
        self.page.hover(selector)

    def drag_and_drop(self, source_selector, target_selector):
        source = self.page.query_selector(source_selector)
        target = self.page.query_selector(target_selector)
        self.page.mouse.move(source.bounding_box()['x'], source.bounding_box()['y'])
        self.page.mouse.down()
        self.page.mouse.move(target.bounding_box()['x'], target.bounding_box()['y'])
        self.page.mouse.up()

    def type_text(self, selector, text):
        self.page.wait_for_selector(selector)
        self.page.fill(selector, text)

    def open_new_tab(self, url):
        new_page = self.page.context.new_page()
        new_page.goto(url)

    def switch_to_tab(self, index):
        self.page.context.pages[index].bring_to_front()

    def close_current_tab(self):
        self.page.close()

    def assert_element_visible(self, selector):
        assert self.page.is_visible(selector)

    def assert_text_present(self, selector, expected_text):
        element_text = self.page.text_content(selector)
        assert expected_text in element_text