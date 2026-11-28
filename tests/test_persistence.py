"""Unit tests for Roster persistence — Lab 7, Task 3 (mocking File I/O)."""

import pytest

from gradebook.gradebook import GradeBookIOError, Roster, Student


def _two_student_roster():
    roster = Roster()
    s1 = Student("Ali", 101)
    s1.scores = [80, 90]
    s2 = Student("Sara", 102)
    s2.scores = [70]
    roster.students = [s1, s2]
    return roster


def test_save_to_file_writes_expected_content(mocker, tmp_path):
    mocked_open = mocker.patch("builtins.open", mocker.mock_open())
    roster = _two_student_roster()

    roster.save_to_file("/tmp/gradebook-any.txt")  # path is fake; open is mocked

    handle = mocked_open.return_value
    written = "".join(str(arg) for call in handle.writelines.call_args_list for arg in call.args)
    assert "101,Ali,80;90\n" in written
    assert "102,Sara,70\n" in written
    mocked_open.assert_called_once_with("/tmp/gradebook-any.txt", "w", encoding="utf-8")


def test_save_to_file_wraps_oserror_in_gradebookioerror(mocker):
    mocker.patch("builtins.open", side_effect=OSError("disk full"))
    roster = _two_student_roster()

    with pytest.raises(GradeBookIOError) as excinfo:
        roster.save_to_file("/anywhere/records.txt")

    assert "could not save roster" in str(excinfo.value)
    assert excinfo.value.__cause__ is not None  # original OSError preserved


def test_save_to_file_round_trip_real_file(tmp_path):
    roster = _two_student_roster()
    path = tmp_path / "records.txt"
    roster.save_to_file(str(path))

    loaded = Roster().load_from_file(str(path))
    assert [s.roll_no for s in loaded.students] == [101, 102]
    assert loaded.students[0].scores == [80, 90]


def test_load_from_file_missing_file_raises_gradebookioerror(tmp_path):
    with pytest.raises(GradeBookIOError):
        Roster().load_from_file(str(tmp_path / "does-not-exist.txt"))
