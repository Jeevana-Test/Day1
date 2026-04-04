import pytest
from playwright.sync_api import Page

from tests.pages.task_page import TaskPage


@pytest.fixture()
def task_page(page: Page, base_url: str) -> TaskPage:
    tp = TaskPage(page, base_url)
    tp.go_to_tasks()
    return tp


def test_page_title(task_page: TaskPage):
    assert task_page.get_title() == "Tasks"


def test_add_task_appears_in_list(task_page: TaskPage):
    task_page.add_task("Buy groceries")
    assert "Buy groceries" in task_page.get_task_titles()


def test_add_task_with_jira_and_description(
    task_page: TaskPage,
):
    task_page.add_task(
        "Deploy service",
        jira_id="PROJ-42",
        description="Deploy to staging",
    )
    assert "Deploy service" in task_page.get_task_titles()


def test_empty_title_shows_error(task_page: TaskPage):
    task_page.add_task("")
    assert task_page.get_error_message() != ""


def test_set_status_updates_task(task_page: TaskPage):
    task_page.add_task("Status Test Task")
    task_page.set_status("Status Test Task", "Done")
    status = task_page.get_task_status("Status Test Task")
    assert status == "Done"
