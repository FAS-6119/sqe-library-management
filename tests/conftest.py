"""Shared pytest fixtures — sqe-library-management.

Fixture scope guidance (see docs/unit-testing-notes.md):
- function scope (default): fresh, isolated state per test — use unless setup is expensive.
- module scope: one shared instance per test module — use for expensive, read-only,
  side-effect-free setup (e.g. generating a large seeded roster) that many tests in the
  module reuse; never mutate module-scoped state from a test.
"""

import pytest

from gradebook.gradebook import Roster, Student


@pytest.fixture
def fresh_student():
    """Default (function) scope — a brand-new student every test."""
    return Student("Ali", 101)


@pytest.fixture
def enrolled_student():
    """Default scope — a single finalised-ish student with two scores."""
    s = Student("Ali", 101)
    s.scores = [80, 90]
    return s


@pytest.fixture
def populated_roster():
    """Default scope — two students: Ali 80/90 (avg 85.5), Sara 70 (avg 70.0)."""
    roster = Roster()
    s1 = Student("Ali", 101)
    s1.add_score(80)
    s1.add_score(90)
    s2 = Student("Sara", 102)
    s2.add_score(70)
    roster.add_student(s1)
    roster.add_student(s2)
    return roster


@pytest.fixture(scope="module")
def big_seed_roster():
    """Module scope — expensive to build (50 seeded students), treated as read-only.

    Use when many tests in a module need the same large roster and mutation would
    leak between tests; otherwise prefer function scope for isolation.
    """
    roster = Roster()
    for i in range(50):
        # letters-only names (digits would fail validate_name)
        name = f"Student {chr(65 + i // 26)}{chr(65 + i % 26)}"
        s = Student(name, 1000 + i)
        for sc in (
            60 + (i * 7) % 41,
            55 + (i * 13) % 46,
        ):  # two deterministic scores each
            s.add_score(sc)
        roster.add_student(s)
    return roster
