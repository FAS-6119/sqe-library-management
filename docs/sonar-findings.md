# Sonar Findings & Triage (Lab 10)

## Status legend

- ✅ FIXED / DONE — executed and verified in this repository.
- ⏳ PENDING USER ACTION — requires your SonarCloud sign-in / dashboard (the sandbox automation
  token has no SonarCloud scope; I will not fabricate findings).

## 1. Connection & first scan (Task 1)

**Option A (zero-config, recommended):** at https://sonarcloud.io sign in with GitHub →
**+ → Analyze new project** → select `FAS-6119/sqe-library-management` → enable **Automatic
Analysis**. No token, no CI needed; SonarCloud analyzes every push automatically.

**Option B (CI-backed scan, workflow committed):** `.github/workflows/sonar.yml` is included —
it is `workflow_dispatch` only (no red ❌ on push; Lab 14 CI is out of scope). Add `SONAR_TOKEN`
(SonarCloud → My Account → Security) as a repo secret (Settings → Secrets and variables → Actions),
then Actions → "SonarCloud (manual scan)" → Run workflow. Results appear on the same SonarCloud
dashboard.

`sonar-project.properties` is committed (sources=src, tests=tests, python 3.10). ⏳ Screenshot of
the first Dashboard overview (Bugs / Vulnerabilities / Code Smells / Coverage / Duplications) —
save as `screenshots/lab10-sonar-before.png` (see docs/SCREENSHOTS.md).

## 2. Triage method (Task 2)

Rules applied to each finding: Blocker/Critical (Bugs & Vulnerabilities) fixed first, then Major
code smells, then Minor/Info; duplications either extracted or justified.

**Local pre-triage executed with ruff 0.17.6** ( approximation of Sonar's rule pack — NOT a Sonar
substitute; its findings and fixes are listed because they are real and verified):

| # | Rule (local) | File:line | Severity (est.) | Risk in one sentence | Fix |
|---|--------------|-----------|-----------------|----------------------|-----|
| 1 | F401 unused-import (Sonar ≈ python:S1128) | tests/test_add_score_parametrized.py:9 | Minor | Dead import misleads readers about dependencies | removed |
| 2 | I001 unsorted-imports (≈ python:S2208/style) | src/gradebook/__init__.py:3 | Info | Inconsistent import order — merge-noise and lint drift | re-sorted |
| 3 | RUF022 __all__ sort (style/maintainability) | src/gradebook/__init__.py:23 | Info | Export list drift makes API surface review harder | sorted |
| 4 | FURB122 write-in-loop (≈ python:S1172-class) | src/gradebook/gradebook.py:217 | Minor | Loop-with-side-effects harder to reason about than one call | `writelines([list])` |
| 5 | W605/S-style naming nit (ruff format) | 11 files | Info | Inconsistent formatting | formatted |
| 6 | magic numbers (proactive; ≈ python:S109) | src/gradebook/gradebook.py | Major (est.) | Undocumented cut-offs (60/70/80/90) invite silent edits | already named constants (`GRADE_A_CUTOFF`…) — verified by design |
| 7 | bare `except:` sweep | whole src/ | Major (est.) | Swallowing the world hides corruption — Sonar python:S5754 | none present; `except OSError` wrapped into `GradeBookIOError` (Lab 7) — verified |
| 8 | duplication sweep | src/gradebook | Minor (est.) | Duplicated blocks diverge over time | shared helpers `_rank_key`, `_has_roll_no`, `_is_number` extracted (Labs 7–8) |

**Real SonarCloud findings (from your first scan) go here** — template per row:

| Rule | File:line | Severity | Risk (one sentence) | Commit/PR |
|------|-----------|----------|---------------------|-----------|
| e.g. python:S5754 | … | Blocker/Critical/Major/Minor/Info | … | `fix(…): …` |

⏳ PENDING: paste the dashboard's issues export (or list top 8 manually) — I will then produce the
final triage table and any missing fixes immediately.

## 3. Task 3 — Bugs & Vulnerabilities

Known state: **zero Bugs/Vulnerabilities** were introduced deliberately *as long as the earlier
issues (#7/#8/#9/#12 and the Lab 9 percentile off-by-one) stayed fixed* — they were, all four are
closed with PRs. The one deliberate "loose validation" (report decimal truncation, issue #10) is a
documented **wontfix**, not a Sonar Bug. If the first scan reports any Bug/Vulnerability, treat it as
a genuine finding — do not suppress; fix on a branch with the message
`fix(scope): <rule-id> — <summary>` and reference this file.

⏳ PENDING: first scan → any real Bugs/Vulnerabilities get fixed here (I will do it the moment you
share the report or enable Automatic Analysis on this public repo — coverage of the repo URL:
https://sonarcloud.io/project/overview?id=FAS-6119_sqe-library-management).

## 4. Task 4 — Code smells & duplication

Fixed proactively (verified): magic numbers → named constants (grade cut-offs, limits); imports
tidied; format normalized; helpers extracted; report uses `rank_students` (single source of truth).
⏳ PENDING: after first scan, burn down ≥ 5 additional smells flagged by Sonar itself (commits will
reference exact rule IDs, e.g. `fix(gradebook): avoid bare except per python:S5754`).

## 5. Task 5 — Re-scan & Quality Gate

⏳ PENDING (your side): after fixes land, SonarCloud re-analyzes on push (Automatic Analysis).
Capture before/after dashboard screenshots → `screenshots/lab10-sonar-after.png`. Confirm Quality
Gate = **Passed**. Re-run the pytest suite to confirm no behavioural regression:
`pytest` → last recorded **105 passed**.

## 6. Notes

- Static analysis complements, it does not replace, dynamic testing (Labs 5–11). Coverage feeding
  Sonar comes from Lab 11's `--cov-report=xml` + CI (Lab 14).
- The Quality Gate is typically "no new Bugs/Vulnerabilities, ≥80% coverage on new code" — the repo
  is expected to pass cleanly given Labs 5–11.
