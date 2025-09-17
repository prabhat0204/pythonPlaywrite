from playwright.sync_api import sync_playwright

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username_input = "input[name='username']"
        self.password_input = "input[name='password']"
        self.login_button = "button[type='submit']"
        self.alert = "div.alert"
        self.dropdown = "select#dropdown"

    def enter_username(self, username):
        self.page.fill(self.username_input, username)

    def enter_password(self, password):
        self.page.fill(self.password_input, password)

    def click_login(self):
        self.page.click(self.login_button)

    def handle_alert(self):
        if self.page.is_visible(self.alert):
            self.page.click(self.alert + " button")

    def select_from_dropdown(self, value):
        self.page.select_option(self.dropdown, value)

    def wait_for_element(self, locator):
        self.page.wait_for_selector(locator)

    def switch_to_new_window(self):
        self.page.wait_for_event("popup")

    def hover_on_element(self, locator):
        self.page.hover(locator)

    def drag_and_drop(self, source_locator, target_locator):
        self.page.drag_and_drop(source_locator, target_locator)

    def test_valid_login(self):
        self.enter_username("valid_user")
        self.enter_password("valid_password")
        self.click_login()
        self.wait_for_element("div.success")  # Example assertion
        assert self.page.is_visible("div.success")

    def test_invalid_login(self):
        self.enter_username("invalid_user")
        self.enter_password("invalid_password")
        self.click_login()
        self.wait_for_element("div.error")  # Example assertion
        assert self.page.is_visible("div.error")

    def test_alert_handling(self):
        self.click_login()
        self.handle_alert()
        self.wait_for_element("div.alert")  # Example assertion
        assert self.page.is_visible("div.alert")

    def test_dropdown_selection(self):
        self.select_from_dropdown("option_value")
        self.wait_for_element("div.selected")  # Example assertion
        assert self.page.is_visible("div.selected")

def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        login_page = LoginPage(page)

        page.goto("http://example.com/login")

        # Test case: Valid login
        login_page.test_valid_login()

        # Test case: Invalid login
        login_page.test_invalid_login()

        # Test case: Alert handling
        login_page.test_alert_handling()

        # Test case: Dropdown selection
        login_page.test_dropdown_selection()

        browser.close()

if __name__ == "__main__":
    run_tests()