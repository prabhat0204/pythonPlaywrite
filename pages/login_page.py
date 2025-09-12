from playwright.sync_api import Page, sync_playwright, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def fill_username(self, username: str):
        self.page.fill('input[name="username"]', username)

    def fill_password(self, password: str):
        self.page.fill('input[name="password"]', password)

    def click_login_button(self):
        self.page.click('button[type="submit"]')

    def handle_alert(self):
        self.page.on('dialog', lambda dialog: dialog.accept())

    def select_dropdown_option(self, selector: str, option: str):
        self.page.select_option(selector, option)

    def wait_for_element(self, selector: str):
        self.page.wait_for_selector(selector)

    def switch_to_new_tab(self):
        self.page.context.on('page', lambda new_page: new_page.bring_to_front())

def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        login_page = LoginPage(page)
        page.goto('https://example.com/login')
        login_page.fill_username('valid_user')
        login_page.fill_password('valid_password')
        login_page.click_login_button()
        expect(page).to_have_url('https://example.com/dashboard')  # Example assertion
        context.close()
        browser.close()

def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        login_page = LoginPage(page)
        page.goto('https://example.com/login')
        login_page.fill_username('invalid_user')
        login_page.fill_password('invalid_password')
        login_page.click_login_button()
        expect(page.locator('text=Invalid credentials')).to_be_visible()  # Example assertion
        context.close()
        browser.close()

def test_alert_handling():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        login_page = LoginPage(page)
        page.goto('https://example.com/login')
        login_page.fill_username('user_with_alert')
        login_page.fill_password('password')
        login_page.click_login_button()
        login_page.handle_alert()  # Handle alert after login attempt
        expect(page).to_have_url('https://example.com/dashboard')  # Example assertion
        context.close()
        browser.close()

def test_dropdown_selection():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        login_page = LoginPage(page)
        page.goto('https://example.com/login')
        login_page.select_dropdown_option('select[name="role"]', 'admin')  # Example dropdown
        login_page.fill_username('admin_user')
        login_page.fill_password('admin_password')
        login_page.click_login_button()
        expect(page).to_have_url('https://example.com/dashboard')  # Example assertion
        context.close()
        browser.close()