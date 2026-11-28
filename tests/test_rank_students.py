"""TDD tests for rank_students — Lab 8 (Red-Green-Refactor)."""

import pytest

from gradebook.gradebook import Roster, Student, rank_students


def make_student(name, roll_no, scores):
    s = Student(name, roll_no)
    s.scores = list(scores)
    return s


def test_rank_students_empty_roster_returns_empty_list():
    roster = Roster()
    assert rank_students(roster) == []


def test_rank_students_single_student_roster():
    roster = Roster()
    lone = make_student("Ali", 101, [80])
    roster.register(lone)
    assert rank_students(roster) == [lone]


def test_rank_students_orders_by_average_descending():
    roster = Roster()
    low = make_student("Low", 103, [50, 60])     # 55
    high = make_student("High", 101, [90, 95])   # 92.5
    mid = make_student("Mid", 102, [70, 80])     # 75
    for s in (low, high, mid):
        roster.register(s)
    assert [s.name for s in rank_students(roster)] == ["High", "Mid", "Low"]


def test_rank_students_breaks_ties_alphabetically():
    roster = Roster()
    zoe = make_student("zoe", 301, [70])       # identical average 70.0
    amy = make_student("Amy", 302, [70])
    for s in (zoe, amy):                        # insertion order: zoe first
        roster.register(s)
    assert [s.name for s in rank_students(roster)] == ["Amy", "zoe"]   # alphabetical, case-insensitive


def test_rank_students_identical_average_and_name_ordered_by_roll_no():
    roster = Roster()
    first = make_student("Ali", 305, [70, 80])    # avg 75 — inserted first
    second = make_student("Ali", 303, [70, 80])   # same avg, same name, lower roll_no
    roster.register(first)
    roster.register(second)
    assert [s.roll_no for s in rank_students(roster)] == [303, 305]


# --- percentile() tests (Lab 9 review follow-up) ---
from gradebook.gradebook import percentile


def test_percentile_sole_student_is_100():
    roster = Roster()
    s = make_student("Ali", 101, [80])
    roster.register(s)
    assert percentile(s, roster) == 100.0


def test_percentile_mid_field():
    roster = Roster()
    low = make_student("Low", 103, [50])     # 50
    mid = make_student("Mid", 102, [70])     # 70
    high = make_student("High", 101, [90])   # 90
    for s in (low, mid, high):
        roster.register(s)
    assert percentile(mid, roster) == pytest.approx(50.0)    # 1 of 2 others below
    assert percentile(high, roster) == pytest.approx(100.0)
    assert percentile(low, roster) == pytest.approx(0.0)


def test_percentile_ties_count_as_not_below():
    roster = Roster()
    a = make_student("Amy", 201, [70, 80])    # 75
    b = make_student("Bob", 202, [70, 80])    # 75
    c = make_student("Cid", 203, [90])        # 90
    for s in (a, b, c):
        roster.register(s)
    assert percentile(a, roster) == pytest.approx(0.0)      # tie with Bob: not below
    assert percentile(c, roster) == pytest.approx(100.0)
