"""Module-scoped fixture demonstration — Lab 7, Task 1."""


def test_big_seed_roster_is_consistent(big_seed_roster):
    # module-scoped fixture: built once, reused by every test in this module
    assert len(big_seed_roster.students) == 50
    assert 0.0 < big_seed_roster.class_average() <= 100.0
    assert all(len(s.scores) == 2 for s in big_seed_roster.students)


def test_big_seed_roster_students_have_valid_averages(big_seed_roster):
    assert all(0.0 <= s.average() <= 100.0 for s in big_seed_roster.students)
