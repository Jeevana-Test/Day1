from playwright.sync_api import Page

from tests.pages.base_page import BasePage


class EditHabitPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)

    def update_name(self, new_name: str):
        self.page.fill("input[name='name']", new_name)

    def update_frequency(self, frequency: str):
        self.page.fill(
            "input[name='frequency']", frequency
        )

    def submit(self):
        self.page.click("button[type='submit']")

    def get_error_message(self) -> str:
        el = self.page.locator(".error")
        if el.count():
            return el.inner_text()
        return ""
