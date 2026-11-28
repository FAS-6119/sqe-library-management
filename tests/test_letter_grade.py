import pytest

from gradebook.gradebook import letter_grade


# Equivalence classes for letter_grade(score):
#   invalid-low <0 | F [0-59] | D [60-69] | C [70-79] | B [80-89] | A [90-100] | invalid-high >100
@pytest.mark.parametrize(
    "score,expected",
    [
        (45, "F"),
        (65, "D"),
        (75, "C"),
        (85, "B"),
        (95, "A"),
    ],
)
def test_letter_grade_valid_classes(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-10, 150])
def test_letter_grade_invalid_classes(score):
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize("bad", ["85", None, True])
def test_letter_grade_non_numeric_input(bad):
    with pytest.raises((TypeError, ValueError)):
        letter_grade(bad)
