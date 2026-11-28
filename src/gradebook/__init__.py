"""GradeBook package — public API."""

from gradebook.gradebook import (
    GRADE_A_CUTOFF,
    GRADE_B_CUTOFF,
    GRADE_C_CUTOFF,
    GRADE_D_CUTOFF,
    MAX_NAME_LENGTH,
    MAX_SCORES,
    MAX_SCORE,
    MIN_SCORE,
    GradeBookIOError,
    Roster,
    Student,
    letter_grade,
    percentile,
    rank_students,
    validate_name,
)

__version__ = "0.1.0"

__all__ = [
    "GRADE_A_CUTOFF",
    "GRADE_B_CUTOFF",
    "GRADE_C_CUTOFF",
    "GRADE_D_CUTOFF",
    "MAX_NAME_LENGTH",
    "MAX_SCORES",
    "MAX_SCORE",
    "MIN_SCORE",
    "GradeBookIOError",
    "Roster",
    "Student",
    "letter_grade",
    "percentile",
    "rank_students",
    "validate_name",
]
