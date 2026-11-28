import pytest

from gradebook.gradebook import letter_grade


# Boundary Value Analysis around every cut-off: 0, 60, 70, 80, 90, 100 (domain edges too)
@pytest.mark.parametrize(
    "score,expected",
    [
        (-1, "ValueError"),
        (0, "F"),
        (1, "F"),  # lower domain edge
        (59, "F"),
        (60, "D"),
        (61, "D"),  # F|D cut-off
        (69, "D"),
        (70, "C"),
        (71, "C"),  # D|C cut-off
        (79, "C"),
        (80, "B"),
        (81, "B"),  # C|B cut-off
        (89, "B"),
        (90, "A"),
        (91, "A"),  # B|A cut-off
        (99, "A"),
        (100, "A"),
        (101, "ValueError"),  # upper domain edge
    ],
)
def test_letter_grade_boundary_values(score, expected):
    if expected == "ValueError":
        with pytest.raises(ValueError):
            letter_grade(score)
    else:
        assert letter_grade(score) == expected


# Explicit focus on the A/B cut-off (worked example): 89 -> B, 90 -> A, 91 -> A
@pytest.mark.parametrize("score,expected", [(89, "B"), (90, "A"), (91, "A")])
def test_letter_grade_boundary_90(score, expected):
    assert letter_grade(score) == expected
