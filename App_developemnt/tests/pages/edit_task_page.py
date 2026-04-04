from playwright.sync_api import Page

from tests.pages.base_page import BasePage


class EditTaskPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)

    def update_title(self, new_title: str):
        self.page.fill("input[name='title']", new_title)
        self.page.click("button[type='submit']")

    def get_error_message(self) -> str:
        el = self.page.locator(".error")
        #write a code for teh error message
        if el.count():
            return el.inner_text()
        return ""
