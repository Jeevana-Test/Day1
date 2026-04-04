import pytest
from playwright.sync_api import Page

from tests.pages.edit_task_page import EditTaskPage
from tests.pages.task_page import TaskPage


@pytest.fixture()
def task_page(page: Page, base_url: str) -> TaskPage:
    tp = TaskPage(page, base_url)
    tp.go_to_tasks()
    return tp


def test_edit_task_updates_title(
    task_page: TaskPage, page: Page, base_url: str
):
    task_page.add_task("Original Title")
    task_page.navigate_to_edit("Original Title")
    edit_page = EditTaskPage(page, base_url)
    edit_page.update_title("Updated Title")
    assert "Updated Title" in task_page.get_task_titles()


def test_edit_task_empty_title_shows_error(
    task_page: TaskPage, page: Page, base_url: str
):
    task_page.add_task("Task To Edit")
    task_page.navigate_to_edit("Task To Edit")
    edit_page = EditTaskPage(page, base_url)
    edit_page.update_title("")
    assert edit_page.get_error_message() != ""


def test_delete_task_removes_from_list(
    task_page: TaskPage,
):
    task_page.add_task("Task To Delete")
    task_page.delete_task("Task To Delete")
    assert (
        "Task To Delete"
        not in task_page.get_task_titles()
    )
