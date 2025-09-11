from playwright.sync_api import sync_playwright

class MultipleWindowsPage:
    def __init__(self, browser):
        self.browser = browser
        self.main_window = None
        self.current_page = None

    def open_new_window(self, url):
        context = self.browser.new_context()
        self.current_page = context.new_page()
        self.current_page.goto(url)
        if not self.main_window:
            self.main_window = context

    def switch_to_window(self, window_index):
        contexts = self.browser.contexts
        if window_index < len(contexts):
            self.current_page = contexts[window_index].pages[0]

    def perform_action_in_window(self, action, *args):
        if action == "click":
            self.current_page.click(*args)
        elif action == "type":
            self.current_page.fill(*args)
        elif action == "select":
            self.current_page.select_option(*args)
        elif action == "alert":
            self.current_page.on("dialog", lambda dialog: dialog.accept())
        self.current_page.wait_for_timeout(1000)  # Implicit wait

    def close_current_window(self):
        if self.current_page:
            self.current_page.context.close()
            self.current_page = None

    def return_to_main_window(self):
        if self.main_window:
            self.current_page = self.main_window.pages[0]

def run_playwright():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        multiple_windows = MultipleWindowsPage(browser)
        multiple_windows.open_new_window("https://example.com")
        # Additional actions can be performed here
        browser.close()

if __name__ == "__main__":
    run_playwright()