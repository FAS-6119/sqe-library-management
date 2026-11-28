"""Consolidated parametrized sweep for add_score() — Lab 7, Task 4.

Single consolidated function (with ids= documenting each case) replacing the
previously separate single-purpose tests for add_score().
"""

import pytest


@pytest.mark.parametrize(
    "score,expected_outcome,expected_scores",
    [
        (0, "accepted", [0]),
        (1, "accepted", [1]),
        (50, "accepted", [50]),
        (99, "accepted", [99]),
        (100, "accepted", [100]),  # boundary: max inclusive
        (-1, "ValueError", []),
        (-100, "ValueError", []),
        (101, "ValueError", []),  # boundary: max+1
        (150, "ValueError", []),
    ],
    ids=[
        "boundary-min-0",
        "low-valid",
        "mid-valid",
        "high-valid",
        "boundary-max-100",
        "below-min-negative",
        "far-below-min",
        "above-max-101",
        "far-above-max",
    ],
)
def test_add_score_consolidated(
    fresh_student, score, expected_outcome, expected_scores
):
    if expected_outcome == "accepted":
        fresh_student.add_score(score)
        assert fresh_student.scores == expected_scores
    else:
        with pytest.raises(ValueError):
            fresh_student.add_score(score)
        assert fresh_student.scores == []
