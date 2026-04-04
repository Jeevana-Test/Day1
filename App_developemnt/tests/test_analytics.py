import pytest
from playwright.sync_api import Page

from tests.pages.analytics_page import AnalyticsPage
from tests.pages.habit_page import HabitPage
from tests.pages.task_page import TaskPage


@pytest.fixture()
def task_page(page: Page, base_url: str) -> TaskPage:
    tp = TaskPage(page, base_url)
    tp.go_to_tasks()
    return tp


@pytest.fixture()
def habit_page(page: Page, base_url: str) -> HabitPage:
    hp = HabitPage(page, base_url)
    hp.go_to_habits()
    return hp


@pytest.fixture()
def analytics_page(
    page: Page, base_url: str
) -> AnalyticsPage:
    return AnalyticsPage(page, base_url)


def test_analytics_total_tasks(
    task_page: TaskPage,
    analytics_page: AnalyticsPage,
):
    task_page.add_task("Analytics Task 1")
    task_page.add_task("Analytics Task 2")
    analytics_page.go_to_analytics()
    assert analytics_page.get_total_tasks() >= 2


def test_analytics_done_percentage(
    task_page: TaskPage,
    analytics_page: AnalyticsPage,
):
    task_page.add_task("Pct Task A")
    task_page.add_task("Pct Task B")
    task_page.set_status("Pct Task A", "Done")
    analytics_page.go_to_analytics()
    pct = analytics_page.get_done_percentage()
    assert 0 < pct <= 100


def test_analytics_top_habit(
    habit_page: HabitPage,
    analytics_page: AnalyticsPage,
):
    habit_page.add_habit("Yoga", "Daily")
    habit_page.add_habit("Running", "Daily")
    habit_page.checkin_habit("Yoga")
    analytics_page.go_to_analytics()
    assert analytics_page.get_top_habit() != ""
