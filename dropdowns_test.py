from playwright.sync_api import sync_playwright

def setup():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto('http://example.com/login')
        page.fill('input[name="username"]', 'user')
        page.fill('input[name="password"]', 'pass')
        page.click('button[type="submit"]')
        return page, browser

def teardown(browser):
    browser.close()

def test_select_option():
    page, browser = setup()
    try:
        page.select_option('select#dropdown', 'Z to A')
        selected_value = page.evaluate('() => document.querySelector("select#dropdown").value')
        assert selected_value == 'Z to A'
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        teardown(browser)

def test_multiple_selection():
    page, browser = setup()
    try:
        page.select_option('select#multi-select', ['option1', 'option2'])
        selected_values = page.evaluate('() => Array.from(document.querySelectorAll("select#multi-select option:checked")).map(option => option.value)')
        assert 'option1' in selected_values
        assert 'option2' in selected_values
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        teardown(browser)

if __name__ == "__main__":
    test_select_option()
    test_multiple_selection()