# Boundary Value Analysis — GradeBook (Lab 6)

BVA targets the edges where off-by-one defects hide (`<` vs `<=`, forgotten edges). For every
boundary we test `min-1, min, min+1` and `max-1, max, max+1`.

## 1. `letter_grade(score)` — domain edges + the four band cut-offs

| Boundary | v-1 | v | v+1 | Expected (v-1 / v / v+1) |
|----------|-----|-----|-----|--------------------------|
| Lower domain edge 0 | -1 (err) | 0 | 1 | ValueError / F / F |
| F\|D cut-off 60 | 59 | 60 | 61 | F / D / D |
| D\|C cut-off 70 | 69 | 70 | 71 | D / C / C |
| C\|B cut-off 80 | 79 | 80 | 81 | C / B / B |
| B\|A cut-off 90 | 89 | 90 | 91 | B / A / A |
| Upper domain edge 100 | 99 | 100 | 101 | A / A / ValueError |

`tests/test_letter_grade_bva.py` — 18 parametrized cases (≥ 15 required) + an explicit A/B
cut-off focus test. All pass — `letter_grade` was correctly inclusive of lower bounds.

## 2. Scores-per-student — `Student.add_score()` (REQ-5)

| State (current count) | add one more? | Expected |
|-----------------------|---------------|----------|
| 0 recorded | → 1 | accepted |
| 1 recorded | → 2 | accepted |
| 2 recorded | → 3 | accepted |
| 5 recorded | → 6 | accepted |
| **6 recorded** | **→ 7** | **rejected (ValueError)** |

**Genuine defect found (issue #12).** The baseline check was `len(scores) > MAX_SCORES`, so a
6-score record passed the guard and a **7th score was silently accepted**. BVA caught it:

```
FAILED tests/test_roster.py::test_add_score_at_count_boundary[six->seven-rejected]
1 failed, 77 passed
```

Root cause: wrong comparison operator at the exact boundary. Fix (same commit series, `7af30e2`):
`len(scores) >= MAX_SCORES` → reject when a 6-score record attempts a 7th.
Fix verified: `python3 -m pytest` → **78 passed**
(`reports/lab06-pytest-before-fix.txt` / `reports/lab06-pytest-after-fix.txt`).

The defect was filed as GitHub issue **#12** during Lab 4 manual execution (TC-013), confirmed by
BVA here, fixed, and auto-closed by the Lab 6 pull request (`Fixes #12`).

Finalisation-side boundary (`Roster.add_student`, Lab 5 rule 1–6): 0 → ValueError, 1/5/6 →
accepted, 8 → ValueError — covered by `test_add_student_scores_per_student_rule` (Lab 5) and
`test_letter_grade_bva.py`'s siblings in `test_roster.py`.

## 3. Name length — `validate_name(name)` (50-char max, REQ-2)

| Boundary | Length | Expected |
|----------|--------|----------|
| Minimum (empty) | 0 | ValueError |
| Minimum (1 char) | 1 | accepted |
| Just below max | 49 | accepted |
| Maximum | 50 | accepted |
| One above max | 51 | ValueError |

All five behave correctly — `validate_name` uses `len(name) > MAX_NAME_LENGTH` (correct operator).
**No defect found** at the name boundary; documented as verified-correct.

## 4. EP + BVA combined coverage of the three domains

| Domain | EP (Lab 5) | BVA (Lab 6) |
|--------|-----------|-------------|
| letter_grade bands | representatives per band + invalid | all band edges ± 1, domain edges |
| add_score count | 0 / 3 / 8 representatives (finalise) | 0–1, 5–6, 6–7 transitions |
| validate_name length | 1 / 50 / 51 representatives | 0 / 1 / 49 / 50 / 51 |

The single defect found (#12) sat exactly at a boundary — EP alone (8 as representative) could not
detect it; BVA did. This is the documented EP/BVA complementarity the labs target.

## 5. Notes & limitations

- Float scores like 89.5 exercise "same class as 89" (B) — acceptable per EP; float band edges
  (e.g. 89.9999) follow IEEE-754 ordering and are not separately partitioned.
- BVA on boolean/None inputs is meaningless here (type rejection covered in Lab 5).
