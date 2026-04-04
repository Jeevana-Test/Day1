from typing import List

from playwright.sync_api import Page

from tests.pages.base_page import BasePage


class HabitPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)

    def go_to_habits(self):
        self.navigate("/habits")

    def add_habit(self, name: str, frequency: str = "Daily"):
        self.page.fill("input[name='name']", name)
        self.page.fill(
            "input[name='frequency']", frequency
        )
        self.page.click("button[type='submit']")

    def get_habit_names(self) -> List[str]:
        cells = self.page.locator(
            "table tr td:nth-child(2)"
        )
        return cells.all_inner_texts()

    def get_error_message(self) -> str:
        el = self.page.locator(".error")
        if el.count():
            return el.inner_text()
        return ""

    def get_habit_streak(self, name: str) -> int:
        rows = self.page.locator("table tr").all()
        for row in rows:
            cell = row.locator("td:nth-child(2)")
            if cell.count() and name in cell.inner_text():
                streak_text = row.locator(
                    "td:nth-child(4)"
                ).inner_text()
                return int(streak_text.strip())
        return -1

    def checkin_habit(self, name: str):
        rows = self.page.locator("table tr").all()
        for row in rows:
            cell = row.locator("td:nth-child(2)")
            if cell.count() and name in cell.inner_text():
                row.locator(
                    "form[action*='/checkin'] button"
                ).click()
                return

    def navigate_to_edit(self, name: str):
        rows = self.page.locator("table tr").all()
        for row in rows:
            cell = row.locator("td:nth-child(2)")
            if cell.count() and name in cell.inner_text():
                row.locator("a[href*='/edit']").click()
                return

    def delete_habit(self, name: str):
        rows = self.page.locator("table tr").all()
        for row in rows:
            cell = row.locator("td:nth-child(2)")
            if cell.count() and name in cell.inner_text():
                row.locator(
                    "form[action*='/delete'] button"
                ).click()
                return
