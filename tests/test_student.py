"""Student validation & dunder behaviour — Lab 11 gap closure."""

import pytest

from gradebook.gradebook import Student


def test_roll_no_non_integer_rejected():
    with pytest.raises(TypeError):
        Student("Ali", "101")


def test_roll_no_negative_rejected():
    with pytest.raises(ValueError):
        Student("Ali", -1)


def test_student_letter_grade_property():
    s = Student("Ali", 101)
    s.scores = [90, 95]
    assert s.letter_grade() == "A"
    s2 = Student("Ali", 102)
    assert s2.letter_grade() == "F"      # empty -> 0.0 -> F


def test_student_to_dict():
    s = Student("Ali", 101)
    s.scores = [80, 100]
    assert s.to_dict() == {"name": "Ali", "roll_no": 101, "average": 90.0}
    assert Student("Sara", 102).to_dict()["average"] == 0.0


def test_student_equality_and_hash():
    assert Student("Ali", 101) == Student("Different Name", 101)   # roll_no is identity
    assert Student("Ali", 101) != Student("Ali", 102)
    assert hash(Student("Ali", 101)) == hash(101)
    assert Student("Ali", 101) != "not a student"


def test_student_repr():
    assert "roll_no=101" in repr(Student("Ali", 101))
