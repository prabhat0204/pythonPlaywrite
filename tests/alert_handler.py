package tests

from playwright.sync_api import Page, Dialog

class AlertHandler:
    def __init__(self, page: Page):
        self.page = page
        self.alert_text = None

    def accept_alert(self):
        def handle_dialog(dialog: Dialog):
            dialog.accept()
        self.page.on("dialog", handle_dialog)
        self.page.wait_for_event("dialog")

    def dismiss_alert(self):
        def handle_dialog(dialog: Dialog):
            dialog.dismiss()
        self.page.on("dialog", handle_dialog)
        self.page.wait_for_event("dialog")

    def get_alert_text(self):
        def handle_dialog(dialog: Dialog):
            self.alert_text = dialog.message
        self.page.on("dialog", handle_dialog)
        self.page.wait_for_event("dialog")
        return self.alert_text if self.alert_text is not None else ""

    def send_input_to_prompt(self, input_text: str):
        def handle_dialog(dialog: Dialog):
            if dialog.type == "prompt":
                dialog.accept(input_text)
        self.page.on("dialog", handle_dialog)
        self.page.wait_for_event("dialog")