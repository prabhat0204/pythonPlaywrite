from playwright.sync_api import sync_playwright

def setup():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto('http://example.com/login')
        return page, browser

def teardown(browser):
    browser.close()

def login(page, username, password):
    page.fill('input[name="username"]', username)
    page.fill('input[name="password"]', password)
    page.click('button[type="submit"]')

def test_sorting_dropdown(page):
    page.select_option('select#sort', 'Z to A')
    selected_value = page.evaluate('() => document.querySelector("select#sort").value')
    assert selected_value == 'Z to A'

def test_multiple_selection(page):
    page.select_option('select#multi-select', ['option1', 'option2'])
    selected_values = page.evaluate('() => Array.from(document.querySelectorAll("select#multi-select option:checked")).map(option => option.value)')
    assert 'option1' in selected_values
    assert 'option2' in selected_values

def test_alert_handling(page):
    page.click('button#trigger-alert')
    alert_text = page.evaluate('() => window.alertText')
    assert alert_text == 'Expected Alert Text'

if __name__ == "__main__":
    page, browser = setup()
    try:
        login(page, 'testuser', 'password123')
        test_sorting_dropdown(page)
        test_multiple_selection(page)
        test_alert_handling(page)
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        teardown(browser)