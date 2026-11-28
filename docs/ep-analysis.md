# Equivalence Partitioning Analysis — GradeBook (Lab 5)

EP divides each input domain into classes whose behaviour is uniform; one representative per class
minimises redundancy. Implemented in `tests/test_letter_grade.py`, `tests/test_roster.py`,
`tests/test_validate_name.py`.

## 1. `letter_grade(score)` — numeric score 0–100 → letter band

| Class | Range | Representative | Expected |
|-------|-------|----------------|----------|
| Invalid-low | < 0 | -10 | ValueError |
| F | 0–59 | 45 | 'F' |
| D | 60–69 | 65 | 'D' |
| C | 70–79 | 75 | 'C' |
| B | 80–89 | 85 | 'B' |
| A | 90–100 | 95 | 'A' |
| Invalid-high | > 100 | 150 | ValueError |
| Non-numeric | — ('85', None, True) | — | TypeError |

Boundary-blind-spot note: EP picks e.g. 45 for the F band and never exercises 59/60 — a classic
off-by-one at a band edge would go undetected. That gap is closed in **Lab 6 (BVA)**.

## 2. Scores-per-student rule — `Roster.add_student()` (finalisation)

Business rule (case study + Lab 5): a *finalised* student must hold between 1 and 6 scores.
(REQ-5's 0–6 system rule is enforced at the record level by `Student.add_score`; see Labs 6/11.)

| Class | #scores | Representative | Expected |
|-------|---------|----------------|----------|
| Too few (invalid) | 0 | 0 | ValueError |
| Valid | 1–6 | 3 | student registered |
| Too many (invalid) | 7+ | 8 | ValueError |

Tests: `test_add_student_scores_per_student_rule[zero-scores|three-scores|eight-scores]` — all pass.
Note: the 6-vs-7 boundary itself is a BVA question and is pinned down in Lab 6 (`test_roster.py`
boundary cases), which found the `len > MAX_SCORES` off-by-one → issue **#12**.

## 3. Student name — `validate_name(name)` (REQ-2)

Rule: non-empty string ≤ 50 chars, letters/spaces/hyphens only.

| Class | Representative | Expected |
|-------|----------------|----------|
| Valid — typical single name | 'Ali' | accepted |
| Valid — typical compound | 'Ali Khan', 'Mary-Jane Watson', 'Jean Claude' | accepted |
| Valid — 1 char | 'A' | accepted |
| Valid — 50 chars (max) | 'A' × 50 | accepted |
| Invalid — empty | '' | ValueError |
| Invalid — blank (spaces only) | '   ' | ValueError |
| Invalid — over length (51) | 'A' × 51 | ValueError |
| Invalid — digits/symbols | 'Ali123', 'Ali@Khan', 'Ali_Khan', "Ali#", '-Ali' | ValueError |
| Invalid — non-string | None, 123, ['Ali'] | TypeError |

≥ 4 classes identified as required; boundary lengths (0/1/49/50/51) are handled in Lab 6.

## 4. Execution evidence

Command: `python3 -m pytest -v` (from repo root, `pytest.ini` sets `pythonpath = src`).

```
platform linux -- Python 3.11.2, pytest-9.2.0, pluggy-1.7.0
configfile: pytest.ini
testpaths: tests
plugins: mock-3.17.0, cov-7.1.0
collected 47 items
...
tests/test_validate_name.py::test_validate_name_non_string[bad2] PASSED [100%]
============================== 47 passed in 0.06s ==============================
```

Full log: `reports/lab05-pytest-run.txt`.

## 5. EP limitations observed

1. **Boundary blind spot** — representatives never sit on class edges (59/60/100/101); see Lab 6.
2. **One representative hides two bugs** — an invalid-class pass does not prove the *nearest valid
   value* is accepted; pairing EP with BVA (boundary values) gives the efficient defect-detection
   combination used in Labs 6–7.
3. EP says nothing about *combinations* (e.g. name length × content) — covered partially by the
   compound-name class above; combinatorial testing is out of scope for this lab.
