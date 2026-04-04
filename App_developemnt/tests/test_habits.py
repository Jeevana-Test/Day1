import pytest
from playwright.sync_api import Page

from tests.pages.habit_page import HabitPage


@pytest.fixture()
def habit_page(page: Page, base_url: str) -> HabitPage:
    hp = HabitPage(page, base_url)
    hp.go_to_habits()
    return hp


def test_add_habit_appears_in_list(
    habit_page: HabitPage,
):
    habit_page.add_habit("Exercise", "Daily")
    assert "Exercise" in habit_page.get_habit_names()


def test_empty_name_shows_error(habit_page: HabitPage):
    habit_page.add_habit("", "Daily")
    assert habit_page.get_error_message() != ""


def test_checkin_increments_streak(
    habit_page: HabitPage,
):
    habit_page.add_habit("Meditate", "Daily")
    before = habit_page.get_habit_streak("Meditate")
    habit_page.go_to_habits()
    habit_page.checkin_habit("Meditate")
    after = habit_page.get_habit_streak("Meditate")
    assert after == before + 1


def test_double_checkin_same_day_no_change(
    habit_page: HabitPage,
):
    habit_page.add_habit("Read", "Daily")
    habit_page.checkin_habit("Read")
    after_first = habit_page.get_habit_streak("Read")
    habit_page.go_to_habits()
    habit_page.checkin_habit("Read")
    after_second = habit_page.get_habit_streak("Read")
    assert after_first == after_second


def test_delete_habit_removes_from_list(
    habit_page: HabitPage,
):
    habit_page.add_habit("Habit To Delete", "Weekly")
    habit_page.delete_habit("Habit To Delete")
    assert (
        "Habit To Delete"
        not in habit_page.get_habit_names()
    )
