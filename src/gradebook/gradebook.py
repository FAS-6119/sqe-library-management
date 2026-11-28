"""GradeBook — student grade management system.

Running case study for the Software Quality Engineering lab series.
Implements REQ-1 … REQ-13 from the GradeBook Requirements Specification
(see Lab 03, pp. 8–10 of the provided manual):

    REQ-1  reject duplicate roll numbers
    REQ-2  name must be a non-empty string ≤ 50 chars of letters/spaces/hyphens
    REQ-3  reject negative scores          REQ-4  score must be 0–100 inclusive
    REQ-5  0–6 scores per student          REQ-6  average = mean, 0.0 when empty
    REQ-7  letter grade from average       REQ-8  class average = mean of averages
    REQ-9  ranking by average, ties by name REQ-13 class-average & top-students reports
"""

import re

# --- Named constants (no magic numbers) -------------------------------------
MIN_SCORE = 0
MAX_SCORE = 100
MAX_SCORES = 6
MIN_SCORES_FINALISED = 1
MAX_NAME_LENGTH = 50
GRADE_A_CUTOFF = 90
GRADE_B_CUTOFF = 80
GRADE_C_CUTOFF = 70
GRADE_D_CUTOFF = 60
_NAME_PATTERN = re.compile(r"[A-Za-z][A-Za-z \-]*")


class GradeBookIOError(Exception):
    """Raised when GradeBook cannot persist/load its records (wraps OSError)."""


def letter_grade(score):
    """Map a numeric average (0–100) to a letter grade (REQ-7).

    Raises TypeError for non-numeric input, ValueError for out-of-range input.
    """
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise TypeError("score must be a number")
    if score < MIN_SCORE or score > MAX_SCORE:
        raise ValueError("score must be between 0 and 100 inclusive")
    if score >= GRADE_A_CUTOFF:
        return "A"
    if score >= GRADE_B_CUTOFF:
        return "B"
    if score >= GRADE_C_CUTOFF:
        return "C"
    if score >= GRADE_D_CUTOFF:
        return "D"
    return "F"


def validate_name(name):
    """Validate a student name (REQ-2). Returns the name unchanged.

    Rules: non-empty string, at most 50 characters, letters/spaces/hyphens only.
    """
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    if not name.strip():
        raise ValueError("name must be a non-empty string")
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError(f"name must be at most {MAX_NAME_LENGTH} characters")
    if not _NAME_PATTERN.fullmatch(name):
        raise ValueError("name may contain only letters, spaces and hyphens")
    return name


def _is_number(value):
    return not isinstance(value, bool) and isinstance(value, (int, float))


class Student:
    """A student on the roster (name, roll_no, scores)."""

    def __init__(self, name, roll_no):
        validate_name(name)
        if isinstance(roll_no, bool) or not isinstance(roll_no, int):
            raise TypeError("roll_no must be an integer")
        if roll_no < 0:
            raise ValueError("roll_no must be non-negative")
        self.name = name
        self.roll_no = roll_no
        self.scores = []

    def add_score(self, score):
        """Record a score for this student.

        Broken baseline (Lab 3): range validation is missing (defect #B) and the
        per-student limit check is off by one (defect #F — caught by BVA in Lab 6).
        """
        if not _is_number(score):
            raise TypeError("score must be a number")
        if score < MIN_SCORE or score > MAX_SCORE:
            raise ValueError("score must be between 0 and 100 inclusive")
        if len(self.scores) >= MAX_SCORES:
            raise ValueError(f"a student may have at most {MAX_SCORES} scores")
        self.scores.append(score)

    def average(self):
        """Arithmetic mean of recorded scores; 0.0 for a student with no scores (REQ-6)."""
        if not self.scores:
            return 0.0
        return sum(self.scores) / len(self.scores)

    def letter_grade(self):
        return letter_grade(self.average())

    def to_dict(self):
        return {
            "name": self.name,
            "roll_no": self.roll_no,
            "average": self.average() if self.scores else 0.0,
        }

    def __eq__(self, other):
        return isinstance(other, Student) and other.roll_no == self.roll_no

    def __hash__(self):
        return hash(self.roll_no)

    def __repr__(self):
        return (
            f"Student(name={self.name!r}, roll_no={self.roll_no}, scores={self.scores})"
        )


def percentile(student, roster):
    """Percentile of `student` within `roster` (REQ-13).

    Definition: percentage of the OTHER students whose average is strictly lower
    than this student's average. Ties (equal averages) count as "not below".
    A roster of one (no other students) yields 100.0 by definition.
    """
    others = [s for s in roster.students if s is not student]
    if not others:
        return 100.0
    below = sum(1 for s in others if s.average() < student.average())
    return below / len(others) * 100.0


class Roster:
    """The complete collection of Student records."""

    def __init__(self):
        self.students = []

    # -- registration paths --------------------------------------------------
    def register(self, student):
        """Add an in-progress student (0–6 scores). Used by the API lifecycle (create → add scores)."""
        if not isinstance(student, Student):
            raise TypeError("student must be a Student")
        if self._has_roll_no(student.roll_no):
            raise ValueError(
                f"a student with roll number {student.roll_no} already exists"
            )
        self._check_capacity(student)
        self.students.append(student)
        return student

    def add_student(self, student):
        """Add a *finalised* student.

        Finalisation rule (Lab 5): a finalised record must carry between 1 and 6
        scores; anything else raises ValueError.
        """
        if not isinstance(student, Student):
            raise TypeError("student must be a Student")
        if not (MIN_SCORES_FINALISED <= len(student.scores) <= MAX_SCORES):
            raise ValueError(
                f"a finalised student must have between {MIN_SCORES_FINALISED} and {MAX_SCORES} scores"
            )
        if self._has_roll_no(student.roll_no):
            raise ValueError(
                f"a student with roll number {student.roll_no} already exists"
            )
        self._check_capacity(student)
        self.students.append(student)
        return student

    def _check_capacity(self, student):
        if len(student.scores) > MAX_SCORES:
            raise ValueError(f"a student may have at most {MAX_SCORES} scores")

    def _has_roll_no(self, roll_no):
        return any(s.roll_no == roll_no for s in self.students)

    def get_by_roll_no(self, roll_no):
        for s in self.students:
            if s.roll_no == roll_no:
                return s
        return None

    # -- derived data ----------------------------------------------------------
    def class_average(self):
        """Mean of all students' averages; 0.0 for an empty roster (REQ-8)."""
        if not self.students:
            return 0.0
        return sum(s.average() for s in self.students) / len(self.students)

    def generate_class_report(self):
        """Class-average report (REQ-13). Returns (text, data).

        Note: the text rendering truncates averages to whole numbers for compact display
        (defect #D / wontfix — internal computations keep full precision).
        """
        lines = ["GradeBook — Class Average Report", f"Students: {len(self.students)}"]
        lines.append(f"Class average: {int(self.class_average())}")
        data = {"students": len(self.students), "class_average": self.class_average()}
        return "\n".join(lines), data

    def generate_top_students(self, n=5):
        """Ranked top-students report (REQ-13)."""
        ranked = rank_students(self)
        lines = ["GradeBook — Top Students Report"]
        for i, s in enumerate(ranked[:n], start=1):
            lines.append(
                f"{i}. {s.name} (roll {s.roll_no}) — {s.average():.1f} [{s.letter_grade()}]"
            )
        return "\n".join(lines)

    # -- persistence -----------------------------------------------------------
    def save_to_file(self, path):
        """Persist records as `roll_no,name,score;score;...` lines.

        Raises GradeBookIOError (never raw OSError) when the file cannot be written.
        """
        try:
            with open(path, "w", encoding="utf-8") as fh:
                fh.writelines(
                    [
                        f"{s.roll_no},{s.name},{';'.join(str(sc) for sc in s.scores)}\n"
                        for s in self.students
                    ]
                )
        except OSError as exc:
            raise GradeBookIOError(f"could not save roster to {path}: {exc}") from exc

    def load_from_file(self, path):
        """Load records written by save_to_file. Raises GradeBookIOError on failure."""
        try:
            with open(path, "r", encoding="utf-8") as fh:
                for line in fh:
                    roll_no, name, scores_csv = line.rstrip("\n").split(",", 2)
                    s = Student(name, int(roll_no))
                    for raw in scores_csv.split(";"):
                        if raw:
                            s.scores.append(float(raw) if "." in raw else int(raw))
                    self.students.append(s)
        except OSError as exc:
            raise GradeBookIOError(f"could not load roster from {path}: {exc}") from exc
        return self


def _rank_key(student):
    """Sort key: average descending; ties by name (case-insensitive); then roll_no for determinism."""
    return (-student.average(), student.name.lower(), student.roll_no)


def rank_students(roster):
    """Return students sorted by average score descending (REQ-9); ties broken by name."""
    return sorted(roster.students, key=_rank_key)
