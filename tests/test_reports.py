"""Reports, roster lookup, finalisation capacity guard — Lab 11 gap closure (REQ-13)."""

import pytest

from gradebook.gradebook import MAX_SCORES, Roster, Student


def _populated():
    roster = Roster()
    s1 = Student("Ali", 101)
    s1.scores = [80, 90]
    s2 = Student("Sara", 102)
    s2.scores = [70]
    roster.register(s1)
    roster.register(s2)
    return roster


def test_register_rejects_non_student():
    with pytest.raises(TypeError):
        Roster().register("not a student")


def test_add_student_rejects_non_student():
    with pytest.raises(TypeError):
        Roster().add_student(object())


def test_register_rejects_over_capacity_scores():
    s = Student("Ali", 101)
    s.scores = [70] * (MAX_SCORES + 1)
    with pytest.raises(ValueError):
        Roster().register(s)


def test_get_by_roll_no_hit_and_miss():
    roster = _populated()
    assert roster.get_by_roll_no(102).name == "Sara"
    assert roster.get_by_roll_no(999) is None


def test_generate_class_report():
    roster = _populated()
    text, data = roster.generate_class_report()
    assert "Class Average Report" in text
    assert "Students: 2" in text
    assert data["students"] == 2
    assert data["class_average"] == pytest.approx(77.5)


def test_generate_top_students_report():
    roster = _populated()
    text = roster.generate_top_students(n=2)
    assert "Top Students Report" in text
    assert "Ali" in text and "Sara" in text
    # Ali (85.0) must outrank Sara (70.0)
    assert text.index("Ali") < text.index("Sara")


def test_load_from_file_tolerates_blank_score_segments(tmp_path):
    path = tmp_path / "records.txt"
    path.write_text("101,Ali,\n102,Sara,70;80;\n", encoding="utf-8")  # empty score segments
    loaded = Roster().load_from_file(str(path))
    assert loaded.get_by_roll_no(101).scores == []
    assert loaded.get_by_roll_no(102).scores == [70, 80]
