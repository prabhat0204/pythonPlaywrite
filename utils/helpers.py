from playwright.sync_api import sync_playwright

def wait_for_element_to_be_visible(page, selector):
    page.wait_for_selector(selector, state='visible')

def wait_for_element_to_be_clickable(page, selector):
    page.wait_for_selector(selector, state='attached')
    page.wait_for_selector(selector, state='visible')

def log_error(message):
    print(f"ERROR: {message}")

def extract_sorted_prices(price_elements):
    prices = []
    for element in price_elements:
        price_text = element.inner_text()
        price = float(price_text.replace('$', '').replace(',', '').strip())
        prices.append(price)
    return sorted(prices)

def handle_alert(page, action='accept'):
    dialog = page.wait_for_event('dialog')
    if action == 'accept':
        dialog.accept()
    else:
        dialog.dismiss()

def test_example_case():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        page.goto('http://example.com')

        wait_for_element_to_be_visible(page, 'css_selector')

        page.on('dialog', lambda dialog: dialog.accept())

        page.select_option('dropdown_selector', 'option_value')

        prices = extract_sorted_prices(page.query_selector_all('price_selector'))

        # Handling multiple windows/tabs
        new_page = context.new_page()
        new_page.goto('http://example.com/new_tab')
        wait_for_element_to_be_visible(new_page, 'new_tab_selector')
        new_page.close()

        context.close()
        browser.close()