"""Module-scoped fixture demonstration — Lab 7, Task 1; strengthened assertions in Lab 11.

Replaces the original weak bounds-only assertion (0.0 < avg <= 100.0 — a "coverage
trap": executed the code but checked almost nothing) with exact expected values.
"""

import pytest

from gradebook.gradebook import Roster


def _expected_seed_averages():
    return [(60 + (i * 7) % 41 + 55 + (i * 13) % 46) / 2 for i in range(50)]


def test_big_seed_roster_is_consistent(big_seed_roster):
    assert len(big_seed_roster.students) == 50
    assert [s.average() for s in big_seed_roster.students] == pytest.approx(_expected_seed_averages())
    expected_class = sum(_expected_seed_averages()) / 50
    assert big_seed_roster.class_average() == pytest.approx(expected_class)


def test_big_seed_roster_students_have_valid_averages(big_seed_roster):
    assert all(0.0 <= s.average() <= 100.0 for s in big_seed_roster.students)
    assert big_seed_roster.get_by_roll_no(1000).average() == pytest.approx(57.5)  # i=0
