from typing import List

from playwright.sync_api import Page

from tests.pages.base_page import BasePage


class TaskPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)

    def go_to_tasks(self):
        self.navigate("/tasks")

    def add_task(self, title: str, jira_id: str = "",
                 description: str = ""):
        self.page.fill("input[name='title']", title)
        if jira_id:
            self.page.fill(
                "input[name='jira_id']", jira_id
            )
        if description:
            self.page.fill(
                "textarea[name='description']",
                description,
            )
        self.page.locator(
            "#add-task-form button[type='submit']"
        ).click()

    def get_task_titles(self) -> List[str]:
        rows = self.page.locator(
            "table tr td:nth-child(3)"
        )
        return rows.all_inner_texts()

    def get_error_message(self) -> str:
        el = self.page.locator(".error")
        if el.count():
            return el.inner_text()
        return ""

    def get_task_status(self, title: str) -> str:
        rows = self.page.locator("table tr").all()
        for row in rows:
            cell = row.locator("td:nth-child(3)")
            if cell.count() and title in cell.inner_text():
                sel = row.locator(
                    "select[name='status']"
                )
                if sel.count():
                    return sel.input_value()
        return ""

    def set_status(self, title: str, status: str):
        rows = self.page.locator("table tr").all()
        for row in rows:
            cell = row.locator("td:nth-child(3)")
            if cell.count() and title in cell.inner_text():
                row.locator(
                    "select[name='status']"
                ).select_option(status)
                row.locator(
                    "form[action*='/status'] button"
                ).click()
                return

    def navigate_to_edit(self, title: str):
        rows = self.page.locator("table tr").all()
        for row in rows:
            cell = row.locator("td:nth-child(3)")
            if cell.count() and title in cell.inner_text():
                row.locator("a[href*='/edit']").click()
                return

    def delete_task(self, title: str):
        rows = self.page.locator("table tr").all()
        for row in rows:
            cell = row.locator("td:nth-child(3)")
            if cell.count() and title in cell.inner_text():
                row.locator(
                    "form[action*='/delete'] button"
                ).click()
                return
