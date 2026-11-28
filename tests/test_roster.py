import pytest

from gradebook.gradebook import MAX_SCORES, Roster, Student


# --- Equivalence classes for the scores-per-student rule (Lab 5, Task 3) ---
# Finalisation rule (add_student): 0 scores invalid, 1-6 valid, 7+ invalid.
@pytest.mark.parametrize(
    "n_scores,expect_ok",
    [
        (0, False),
        (3, True),
        (8, False),
    ],
    ids=["zero-scores", "three-scores", "eight-scores"],
)
def test_add_student_scores_per_student_rule(n_scores, expect_ok):
    s = Student("Ali", 101)
    s.scores.extend([70] * n_scores)
    roster = Roster()
    if expect_ok:
        roster.add_student(s)
        assert len(roster.students) == 1
    else:
        with pytest.raises(ValueError):
            roster.add_student(s)


# --- add_score() equivalence classes (REQ-3, REQ-4) ---
@pytest.mark.parametrize("score", [0, 1, 50, 99, 100])
def test_add_score_valid_classes(fresh_student, score):
    fresh_student.add_score(score)
    assert fresh_student.scores == [score]


@pytest.mark.parametrize("score", [-1, -100, 101, 150])
def test_add_score_invalid_range_classes(fresh_student, score):
    with pytest.raises(ValueError):
        fresh_student.add_score(score)
    assert fresh_student.scores == []


@pytest.mark.parametrize("score", ["80", None, True, 85.5j])
def test_add_score_non_numeric_classes(score):
    s = Student("Ali", 101)
    with pytest.raises((TypeError, ValueError)):
        s.add_score(score)


# --- REQ-1 duplicate roll number ---
def test_register_duplicate_roll_number_rejected(enrolled_student):
    roster = Roster()
    roster.register(Student("Ali", 101))
    with pytest.raises(ValueError):
        roster.register(Student("Sara", 101))


def test_add_student_duplicate_roll_number_rejected():
    roster = Roster()
    s1 = Student("Ali", 101)
    s1.scores = [80]
    roster.add_student(s1)
    s2 = Student("Sara", 101)
    s2.scores = [90]
    with pytest.raises(ValueError):
        roster.add_student(s2)


def test_distinct_roll_numbers_accepted(populated_roster):
    assert [s.roll_no for s in populated_roster.students] == [101, 102]


def test_max_scores_constant_is_six():
    assert MAX_SCORES == 6


# --- Boundary Value Analysis: scores-per-student (Lab 6, Task 3) ---
# add_score(): a score may be appended while len < MAX_SCORES (6).
# The boundary pair is "5 recorded -> add allowed (6th, OK)" vs "6 recorded -> add rejected (7th)".
@pytest.mark.parametrize(
    "current,expect_ok",
    [
        (0, True),
        (1, True),
        (2, True),
        (5, True),
        (6, False),
    ],
    ids=["zero->one", "one->two", "two->three", "five->six", "six->seven-rejected"],
)
def test_add_score_at_count_boundary(current, expect_ok):
    s = Student("Ali", 101)
    s.scores = [70] * current
    if expect_ok:
        s.add_score(70)
        assert len(s.scores) == current + 1
    else:
        with pytest.raises(ValueError):
            s.add_score(70)
        assert len(s.scores) == 6
