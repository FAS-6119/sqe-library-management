"""Unit tests for Roster.class_average() — Lab 7, Task 2.

Worked-example note: the manual expects approx(80.0) for the two-student roster,
which does not follow from REQ-6 arithmetic. We assert the correct value:
(85.0 + 70.0) / 2 = 77.5. (TC-014 in docs/test-cases.md instead pins the
[80, 91] / [70] case, i.e. 77.75 — both are approx-verified.)
"""

import pytest

from gradebook.gradebook import Roster


def test_class_average_empty_roster():
    roster = Roster()
    assert roster.class_average() == 0.0


def test_class_average_single_student(fresh_student):
    fresh_student.scores = [73]
    roster = Roster()
    roster.students.append(fresh_student)
    assert roster.class_average() == pytest.approx(73.0)


def test_class_average_multiple_students(populated_roster):
    # Ali 85.0, Sara 70.0 -> mean of averages = 77.5
    assert populated_roster.class_average() == pytest.approx(77.5)


def test_class_average_uses_roster_fixture_not_setup_code(populated_roster):
    # Guards against regression to copy-pasted arrange blocks (Lab 7, Task 1)
    assert [s.average() for s in populated_roster.students] == pytest.approx(
        [85.0, 70.0]
    )
