from playwright.sync_api import Page, Locator, sync_playwright

class UsernamePage:
    def __init__(self, page: Page):
        self.page = page
        self.username_locator: Locator = self.page.locator("input[name='username']")

    def is_username_visible(self) -> bool:
        try:
            if self.username_locator.count() > 0:
                return self.username_locator.is_visible()
            else:
                return False
        except Exception as e:
            print(f"An error occurred while checking username visibility: {e}")
            return False

def run_playwright():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        username_page = UsernamePage(page)

        page.goto("http://example.com")  # Replace with the actual URL
        is_visible = username_page.is_username_visible()
        print(f"Username input is visible: {is_visible}")

        context.close()
        browser.close()

if __name__ == "__main__":
    run_playwright()