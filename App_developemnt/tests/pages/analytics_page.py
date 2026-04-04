from playwright.sync_api import Page

from tests.pages.base_page import BasePage


class AnalyticsPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)

    def go_to_analytics(self):
        self.navigate("/analytics")

    def get_total_tasks(self) -> int:
        text = self.page.locator(
            "#total-tasks"
        ).inner_text()
        return int(text.strip())

    def get_done_percentage(self) -> int:
        text = self.page.locator(
            "#done-pct"
        ).inner_text()
        return int(text.strip().replace("%", ""))

    def get_top_habit(self) -> str:
        el = self.page.locator("#top-habit")
        if el.count():
            return el.inner_text().strip()
        return ""
