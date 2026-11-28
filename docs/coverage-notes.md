# Automated Test Coverage — GradeBook (Lab 11)

Tooling: `pytest-cov 7.1.0` + coverage.py · config in `pytest.ini`
(`addopts = -ra --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=85`).

## 1. Baseline (Task 1) — before gap closure

Command: `pytest --cov=src --cov-branch --cov-report=term-missing` (full log: `reports/lab11-coverage-baseline.txt`)

| File | Line % | Missing (baseline) |
|------|--------|---------------------|
| src/gradebook/__init__.py | 100% | — |
| src/gradebook/gradebook.py | 82% (145 stmts, 24 missed, 60 branches, 7 partial) | 80, 82, 104, 108, 111, 118, 121, 124, 153, 169, 184, 190–193, 208–211, 215–221, 248→247 |
| **TOTAL** | **82%** | |

## 2. The three weakest files/functions (Task 2)

At this stage the package had exactly one substantive module; the weakest three **areas** were:

1. **`Student` object surface** (lines 80–124): `roll_no` TypeError/ValueError paths,
   `letter_grade()` property, `to_dict()`, `__eq__/__hash__/__repr__` — all red.
2. **`Roster` registration guards & lookup** (153, 169, 184, 190–193): non-Student `TypeError`
   in `register`/`add_student`, capacity `ValueError` for > 6 scores, `get_by_roll_no` hit/miss — red.
3. **Reports & round-trip edge** (208–221, 248): `generate_class_report`, `generate_top_students`,
   and the blank-score-segment branch of `load_from_file` — red. (`test_persistence.py`/`test_reports.py`/
   `test_student.py` were added to close these.)

## 3. Gap closure (Task 3)

Added: `tests/test_student.py`, `tests/test_reports.py`; strengthened `tests/test_seed_roster.py` (see §4).

| Metric | Baseline | After |
|--------|----------|-------|
| Line coverage | 82% | **100%** |
| Branch coverage | 88% (60 branches, 7 partial) | **100%** (60/60) |
| Tests | 105 | **118** |

Evidence: `reports/lab11-coverage-after.txt`. HTML report generated (`htmlcov/index.html`, not
committed — see `.gitignore`; screenshot pending per docs/SCREENSHOTS.md, `lab11-coverage-html.png`).

## 4. Coverage ≠ Quality — the "coverage trap" (Task 4)

Weakest-but-high-coverage test before this lab: `tests/test_seed_roster.py::test_big_seed_roster_is_consistent`
asserted only `0.0 < class_average() <= 100.0` and `len(students) == 50`. It *executed* the fixture
completely (high line/branch coverage) yet could not detect a broken `class_average` (any positive
value under 100 passed) — coverage without verification. Strengthened to exact values:

```python
assert [s.average() for s in big_seed_roster.students] == pytest.approx(_expected_seed_averages())
assert big_seed_roster.class_average() == pytest.approx(expected_class)
assert big_seed_roster.get_by_roll_no(1000).average() == pytest.approx(57.5)
```

Now the test pins the algorithm, not just the crash-freedom. Lesson: coverage measures what your
tests *touched*, not what they *checked* — pair every new branch with a value/behaviour assertion.

## 5. Enforced threshold (Task 5)

`pytest.ini` now carries `--cov-fail-under=85`. Verified live:

- Removing 4 gap files (test_reports/test_student/test_persistence/test_seed_roster) →
  **exit code 1**, `FAIL Required test coverage of 85% not reached. Total coverage: 71.63%`
  (`reports/lab11-gate-check-fail.txt`).
- Restoring them → **exit code 0**, `Required test coverage of 85% reached. Total coverage: 100.00%`.
- For calibration (genuine observations from this session): removing only BVA tests left coverage
  at 100% (EP tests hit the same paths — value coverage ≠ path coverage), and removing only the
  reports tests left 89.9% (still passing) — the gate is tuned to trip on *ignored areas* (IO,
  guards, reports), exactly the paths reviewers miss.

## 6. Honest limitations

- 100% is a local-maximum, not a proof: assertion strength (§4) and EP/BVA path review are the
  real quality signals.
- `src/api` and `src/webapp` are excluded from this 100% claim until Labs 12–13 land; the gate is
  scoped `--cov=src`, which will include them automatically once committed.
