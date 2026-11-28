"""TDD tests for rank_students — Lab 8 (Red-Green-Refactor)."""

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
