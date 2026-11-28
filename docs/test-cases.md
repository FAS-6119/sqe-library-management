# Test Cases — GradeBook (Lab 4, Task 2)

Twelve seeded cases (TC-001…TC-012) + TC-013/TC-014 added by the RTM gap analysis (Lab 4, Task 3).
Execution results are recorded twice: **pre-fix** (against the deliberate-defect baseline committed
in `97f6edf`) and **post-fix** (after PRs for issues #7, #8, #9 merged). Linked defect issues are
referenced inline.

| ID | Title | Req | Preconditions | Steps | Expected | Pri | Type | Exec (pre-fix) | Exec (post-fix) |
|----|-------|-----|---------------|-------|----------|-----|------|----------------|-----------------|
| TC-001 | add_score accepts valid input | REQ-3/4 | Student('Ali', 101) | `s.add_score(75)` | scores == [75] | High | Positive/Functional | PASS | PASS |
| TC-002 | add_score rejects negative input | REQ-3 | Student('Ali', 101) | `s.add_score(-5)` | ValueError; scores empty | High | Negative/Functional | **FAIL** — #8 | PASS |
| TC-003 | add_score rejects non-numeric input | REQ-4 | Student('Ali', 101) | `s.add_score('eighty')` | TypeError; scores empty | Medium | Negative/Error-path | PASS | PASS |
| TC-004 | average() of two scores | REQ-6 | s.scores=[80, 90] | `s.average()` | 85.0 (approx) | High | Positive/Functional | PASS | PASS |
| TC-005 | average() with empty scores | REQ-6 | Student with no scores | `s.average()` | 0.0 | High | Negative/Boundary | **FAIL — #7** | PASS |
| TC-006 | average() with single score | REQ-6 | s.scores=[73] | `s.average()` | 73.0 | Medium | Positive/Boundary | PASS | PASS |
| TC-007 | Duplicate roll number rejected | REQ-1 | roster reg. Student('A', 101) | `roster.register(Student('B', 101))` | ValueError | High | Negative/Functional | **FAIL — #9** | PASS |
| TC-008 | Mixed-case name letters accepted | REQ-2 | — | `validate_name('Ali KHAN')` | returns 'Ali KHAN' | Low | Functional/EP | PASS | PASS |
| TC-009 | Max score boundary 100 accepted | REQ-4 | Student('Ali', 101) | `s.add_score(100)` | scores == [100] | High | Boundary | PASS *(vacuous pre-fix; see note)* | PASS |
| TC-010 | Min score boundary 0 accepted | REQ-4 | Student('Ali', 101) | `s.add_score(0)` | scores == [0] | High | Boundary | PASS *(vacuous pre-fix)* | PASS |
| TC-011 | Letter grade, mid-range score | REQ-7 | — | `letter_grade(75)` | 'C' | Medium | Functional/EP | PASS | PASS |
| TC-012 | Letter grade at boundary 60 | REQ-7 | — | `letter_grade(60)` | 'D' (lower bound inclusive) | Medium | Boundary | PASS | PASS |
| TC-013 | 7th score rejected | REQ-5 | s.scores has 6 items | `s.add_score(50)` | ValueError | High | Boundary | **FAIL — #12** | FAIL until Lab 6 fix (#12) |
| TC-014 | Class average = mean of averages | REQ-8 | roster: avg 85.5 and 70.0 | `roster.class_average()` | 77.75 (approx) | Medium | Functional | PASS | PASS |

**Notes**

- TC-009/TC-010 pass on the defective baseline for the wrong reason (no validation existed). They are
  re-verified in the Lab 5 EP suite and Lab 6 BVA suite (59/60/100/101 edges) after fix #8 lands.
- **Negative/error-path cases:** TC-002, TC-003, TC-005, TC-007 (and TC-013) — ≥ 3 satisfied.
- Pre-fix result counts: 4 FAIL / 10 PASS. All 4 failures were filed as issues: #7, #8, #9 (fixed via
  PRs in Lab 3) and #12 (BVA defect `len > MAX_SCORES` off-by-one, fixed in Lab 6).
- **Post-fix** (after PRs for #7/#8/#9 merged; before Lab 6): 13 PASS / 1 FAIL (TC-013 → #12).
- Final state after Lab 6: 14/14 PASS (see `tests/` + Lab 6 evidence).

## Executable cross-check

`python3 - <<'EOF'` harness (see Lab 4 execution log in the PR discussion) replayed every
non-interactive case against `PYTHONPATH=src`; results match the table above. Detailed output is
archived in `reports/lab04-manual-execution.txt`.
