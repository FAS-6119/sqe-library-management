# Requirements Traceability Matrix — GradeBook (Lab 4, Task 3)

RTM links every functional requirement to the test case(s) that verify it. **Gap policy:** any
requirement with zero linked test cases is flagged, and a test case is added to close the gap.

## Scope note

REQ-10/REQ-11 (REST API) are verified in Lab 12 (`tests/test_api_*.py`, docs/api-exploration.md);
REQ-12 (web UI) in Lab 13 (`tests/test_ui_journeys.py`); REQ-13 (reports) by the unit suite and
`docs/test-cases.md` report assertions. Lab 4's manual pass covers the library core.

| REQ | Requirement (abbrev.) | Linked test cases (Lab 4) | Automated coverage | Status |
|-----|----------------------|---------------------------|--------------------|--------|
| REQ-1 | Reject duplicate roll numbers | TC-007 | `tests/test_roster.py::test_duplicate_roll_number_rejected` (Lab 5) + fix PR #C | ✅ traced |
| REQ-2 | Name non-empty ≤50, letters/spaces/hyphens | TC-008 | `tests/test_validate_name.py` (Lab 5/6 boundaries) | ✅ traced |
| REQ-3 | Negative score rejected | TC-002 | `tests/test_roster.py` + Lab 6 BVA | ✅ traced |
| REQ-4 | Score 0–100 inclusive | TC-001, TC-009, TC-010 | `tests/test_validate_name.py` n/a — `test_roster.py` ranges, `test_letter_grade.py` | ✅ traced |
| REQ-5 | Max 6 scores; 7th rejected | **none → GAP FLAGGED → TC-013 added** | `tests/test_roster.py` + Lab 6 BVA (`test_letter_grade_bva.py`/`test_roster.py`) | ✅ gap closed |
| REQ-6 | Average = mean; 0.0 when empty | TC-004, TC-005, TC-006 | `tests/test_roster_average.py` (Lab 7) | ✅ traced |
| REQ-7 | Letter grade from average | TC-011, TC-012 | `tests/test_letter_grade.py` + `tests/test_letter_grade_bva.py` (Labs 5/6) | ✅ traced |
| REQ-8 | Class average = mean of averages | **none → GAP FLAGGED → TC-014 added** | `tests/test_roster_average.py` (Lab 7) | ✅ gap closed |
| REQ-9 | Rank desc, ties by name | n/a (Lab 4 phase) | `tests/test_rank_students.py` (Lab 8, TDD) | ✅ traced (Lab 8) |
| REQ-10 | REST endpoints | n/a | `tests/test_api_*.py` (Lab 12) | ✅ traced (Lab 12) |
| REQ-11 | 404 unknown roll / 400 malformed | n/a | `tests/test_api_students.py` (Lab 12) | ✅ traced (Lab 12) |
| REQ-12 | Web UI journeys | n/a | `tests/test_ui_journeys.py` (Lab 13) | ✅ traced (Lab 13) |
| REQ-13 | Class-average & top-students reports | TC-014 (class average) | `tests/test_reports.py` (Lab 11 gap closure) | ✅ traced |

## Gap closure log

- **REQ-5 had zero linked test cases** in the initial 12. → TC-013 added (7th-score rejection,
  `ValueError`). Pre-fix execution **FAIL**, filed as issue **#12** (off-by-one in `add_score`),
  fixed in Lab 6 (PR reference there).
- **REQ-8 had zero linked test cases.** → TC-014 added (`class_average` = mean of student
  averages). Execution PASS both runs.

No untraced requirements remain.
