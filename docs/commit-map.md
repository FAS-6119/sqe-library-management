# Commit Map — sqe-library-management

> Generated 2026-11-28 from live git data. Every number below is real output; no history was rewritten, padded, or invented.

- `main`: **18 commits** — linear, one squash-merged commit per PR (Lab 2 merge policy: squash-only)
- **All refs combined: 75 unique commits**

| Branch (recreated from merged PR head — see workflow-notes §Branch provenance) | PR | Commits reachable from tip but not from `main`* |
|---|---|---|

* Cumulative: each lab branch descends from the previous one, so counts grow in lab order (Lab 10's tip contains all Labs 1–9 commits). For per-lab granularity read the subject lists below in order.
| `chore/initial-scaffold` | #4 | 2 |
| `fix/issue-7-empty-average` | #13 | 6 |
| `fix/issue-8-negative-score` | #14 | 8 |
| `fix/issue-9-duplicate-roll` | #15 | 9 |
| `test/ep-suite-lab5` | #16 | 11 |
| `fix/bva-boundary-defect` | #17 | 14 |
| `test/unit-testing-lab7` | #18 | 16 |
| `feature/rank-students-tdd` | #19 | 32 |
| `feature/percentile-review` | #20 | 35 |
| `chore/sonarcloud-config` | #21 | 40 |
| `test/coverage-100-gate` | #22 | 42 |
| `feat/flask-api-lab12` | #23 | 44 |
| `feat/ui-journeys-lab13` | #24 | 46 |
| `docs/final-verification` | #25 | 48 |
| `docs/evidence-images` | #26 | 50 |

## Per-branch commit subjects (real `git log` output)

### `chore/initial-scaffold` (PR #4) — 2 commit(s)

- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `chore/sonarcloud-config` (PR #21) — 40 commit(s)

- 0dca4ab feat(sonar): sonar-project.properties + triage docs; static-analysis cleanup (Lab 10)
- c356c8d fix(gradebook): eager writelines(list) so content is mock-verifiable; fix test assertion
- 239083d test(persistence): assert writelines() after static-analysis refactor (fixes Lab 10 pre-scan regression)
- 4c41ac1 refactor(gradebook): static-analysis cleanup (ruff: import order, __all__ sort, write-loop, unused import) - Lab 10 pre-scan
- 9ae0d04 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 71693f6 fix(gradebook): percentile off-by-one, docstring, and tests (review of #20)
- 17e0684 feat(gradebook): percentile() implementation (Lab 9 review candidate)
- 0fd3271 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 58bbfec docs(tdd): cycle log with commit hashes and reflection (Lab 8)
- be4aca1 refactor(gradebook): reports reuse rank_students (cycle 5 refactor)
- 6337239 feat(rank): green - deterministic roll_no tie-break
- 7310b4b test(rank): red - identical average+name ordered by roll number
- 0f8a00c feat(rank): green - tie-break on name (case-insensitive)
- b06555f test(rank): red - identical averages broken alphabetically by name
- 2b59c30 refactor(rank): simplify _rank_key to average-only until cycle 4 (keeps red step honest)
- 987ac2c refactor(rank): extract _rank_key sort tuple (Lab 8 cycle 3 refactor)
- f097df7 feat(rank): green - sort by average descending
- d8dc878 test(rank): red - students ordered by average descending
- 73196e3 feat(rank): green - return roster students for single-student case
- 0ecd790 test(rank): red - single student roster returns that student
- 7371065 feat(rank): green - stub rank_students returning []
- 044c734 test(rank): red - empty roster returns empty list
- 828082b refactor(gradebook): remove premature rank_students to rebuild it test-first (Lab 8 prep)
- b45c4c1 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- d7a03fa test(unit): fixtures, mocked IO, consolidated sweep, notes (Lab 7)
- 13e2921 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `docs/evidence-images` (PR #26) — 50 commit(s)

- d69953e docs(evidence): generate real terminal/diagram evidence images; add manual SonarCloud scan workflow
- 3353faf Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- d2cda5e docs: final verification polish - linear-main evidence, tracker final state (2026-11-28), honest CI badge note
- 763572c Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- c451d8c feat(webapp): minimal Flask UI + Selenium page object + 4 UI journeys (Lab 13)
- fd07fbe Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 2ce0650 feat(api): Flask REST API with 5 endpoints + automated tests (Lab 12)
- c22f8b6 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3358bd3 test(coverage): close gap to 100% line/branch; enforce --cov-fail-under=85 (Lab 11)
- 0a32852 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 0dca4ab feat(sonar): sonar-project.properties + triage docs; static-analysis cleanup (Lab 10)
- c356c8d fix(gradebook): eager writelines(list) so content is mock-verifiable; fix test assertion
- 239083d test(persistence): assert writelines() after static-analysis refactor (fixes Lab 10 pre-scan regression)
- 4c41ac1 refactor(gradebook): static-analysis cleanup (ruff: import order, __all__ sort, write-loop, unused import) - Lab 10 pre-scan
- 9ae0d04 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 71693f6 fix(gradebook): percentile off-by-one, docstring, and tests (review of #20)
- 17e0684 feat(gradebook): percentile() implementation (Lab 9 review candidate)
- 0fd3271 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 58bbfec docs(tdd): cycle log with commit hashes and reflection (Lab 8)
- be4aca1 refactor(gradebook): reports reuse rank_students (cycle 5 refactor)
- 6337239 feat(rank): green - deterministic roll_no tie-break
- 7310b4b test(rank): red - identical average+name ordered by roll number
- 0f8a00c feat(rank): green - tie-break on name (case-insensitive)
- b06555f test(rank): red - identical averages broken alphabetically by name
- 2b59c30 refactor(rank): simplify _rank_key to average-only until cycle 4 (keeps red step honest)
- 987ac2c refactor(rank): extract _rank_key sort tuple (Lab 8 cycle 3 refactor)
- f097df7 feat(rank): green - sort by average descending
- d8dc878 test(rank): red - students ordered by average descending
- 73196e3 feat(rank): green - return roster students for single-student case
- 0ecd790 test(rank): red - single student roster returns that student
- 7371065 feat(rank): green - stub rank_students returning []
- 044c734 test(rank): red - empty roster returns empty list
- 828082b refactor(gradebook): remove premature rank_students to rebuild it test-first (Lab 8 prep)
- b45c4c1 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- d7a03fa test(unit): fixtures, mocked IO, consolidated sweep, notes (Lab 7)
- 13e2921 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `docs/final-verification` (PR #25) — 48 commit(s)

- d2cda5e docs: final verification polish - linear-main evidence, tracker final state (2026-11-28), honest CI badge note
- 763572c Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- c451d8c feat(webapp): minimal Flask UI + Selenium page object + 4 UI journeys (Lab 13)
- fd07fbe Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 2ce0650 feat(api): Flask REST API with 5 endpoints + automated tests (Lab 12)
- c22f8b6 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3358bd3 test(coverage): close gap to 100% line/branch; enforce --cov-fail-under=85 (Lab 11)
- 0a32852 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 0dca4ab feat(sonar): sonar-project.properties + triage docs; static-analysis cleanup (Lab 10)
- c356c8d fix(gradebook): eager writelines(list) so content is mock-verifiable; fix test assertion
- 239083d test(persistence): assert writelines() after static-analysis refactor (fixes Lab 10 pre-scan regression)
- 4c41ac1 refactor(gradebook): static-analysis cleanup (ruff: import order, __all__ sort, write-loop, unused import) - Lab 10 pre-scan
- 9ae0d04 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 71693f6 fix(gradebook): percentile off-by-one, docstring, and tests (review of #20)
- 17e0684 feat(gradebook): percentile() implementation (Lab 9 review candidate)
- 0fd3271 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 58bbfec docs(tdd): cycle log with commit hashes and reflection (Lab 8)
- be4aca1 refactor(gradebook): reports reuse rank_students (cycle 5 refactor)
- 6337239 feat(rank): green - deterministic roll_no tie-break
- 7310b4b test(rank): red - identical average+name ordered by roll number
- 0f8a00c feat(rank): green - tie-break on name (case-insensitive)
- b06555f test(rank): red - identical averages broken alphabetically by name
- 2b59c30 refactor(rank): simplify _rank_key to average-only until cycle 4 (keeps red step honest)
- 987ac2c refactor(rank): extract _rank_key sort tuple (Lab 8 cycle 3 refactor)
- f097df7 feat(rank): green - sort by average descending
- d8dc878 test(rank): red - students ordered by average descending
- 73196e3 feat(rank): green - return roster students for single-student case
- 0ecd790 test(rank): red - single student roster returns that student
- 7371065 feat(rank): green - stub rank_students returning []
- 044c734 test(rank): red - empty roster returns empty list
- 828082b refactor(gradebook): remove premature rank_students to rebuild it test-first (Lab 8 prep)
- b45c4c1 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- d7a03fa test(unit): fixtures, mocked IO, consolidated sweep, notes (Lab 7)
- 13e2921 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `feat/flask-api-lab12` (PR #23) — 44 commit(s)

- 2ce0650 feat(api): Flask REST API with 5 endpoints + automated tests (Lab 12)
- c22f8b6 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3358bd3 test(coverage): close gap to 100% line/branch; enforce --cov-fail-under=85 (Lab 11)
- 0a32852 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 0dca4ab feat(sonar): sonar-project.properties + triage docs; static-analysis cleanup (Lab 10)
- c356c8d fix(gradebook): eager writelines(list) so content is mock-verifiable; fix test assertion
- 239083d test(persistence): assert writelines() after static-analysis refactor (fixes Lab 10 pre-scan regression)
- 4c41ac1 refactor(gradebook): static-analysis cleanup (ruff: import order, __all__ sort, write-loop, unused import) - Lab 10 pre-scan
- 9ae0d04 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 71693f6 fix(gradebook): percentile off-by-one, docstring, and tests (review of #20)
- 17e0684 feat(gradebook): percentile() implementation (Lab 9 review candidate)
- 0fd3271 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 58bbfec docs(tdd): cycle log with commit hashes and reflection (Lab 8)
- be4aca1 refactor(gradebook): reports reuse rank_students (cycle 5 refactor)
- 6337239 feat(rank): green - deterministic roll_no tie-break
- 7310b4b test(rank): red - identical average+name ordered by roll number
- 0f8a00c feat(rank): green - tie-break on name (case-insensitive)
- b06555f test(rank): red - identical averages broken alphabetically by name
- 2b59c30 refactor(rank): simplify _rank_key to average-only until cycle 4 (keeps red step honest)
- 987ac2c refactor(rank): extract _rank_key sort tuple (Lab 8 cycle 3 refactor)
- f097df7 feat(rank): green - sort by average descending
- d8dc878 test(rank): red - students ordered by average descending
- 73196e3 feat(rank): green - return roster students for single-student case
- 0ecd790 test(rank): red - single student roster returns that student
- 7371065 feat(rank): green - stub rank_students returning []
- 044c734 test(rank): red - empty roster returns empty list
- 828082b refactor(gradebook): remove premature rank_students to rebuild it test-first (Lab 8 prep)
- b45c4c1 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- d7a03fa test(unit): fixtures, mocked IO, consolidated sweep, notes (Lab 7)
- 13e2921 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `feat/ui-journeys-lab13` (PR #24) — 46 commit(s)

- c451d8c feat(webapp): minimal Flask UI + Selenium page object + 4 UI journeys (Lab 13)
- fd07fbe Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 2ce0650 feat(api): Flask REST API with 5 endpoints + automated tests (Lab 12)
- c22f8b6 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3358bd3 test(coverage): close gap to 100% line/branch; enforce --cov-fail-under=85 (Lab 11)
- 0a32852 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 0dca4ab feat(sonar): sonar-project.properties + triage docs; static-analysis cleanup (Lab 10)
- c356c8d fix(gradebook): eager writelines(list) so content is mock-verifiable; fix test assertion
- 239083d test(persistence): assert writelines() after static-analysis refactor (fixes Lab 10 pre-scan regression)
- 4c41ac1 refactor(gradebook): static-analysis cleanup (ruff: import order, __all__ sort, write-loop, unused import) - Lab 10 pre-scan
- 9ae0d04 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 71693f6 fix(gradebook): percentile off-by-one, docstring, and tests (review of #20)
- 17e0684 feat(gradebook): percentile() implementation (Lab 9 review candidate)
- 0fd3271 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 58bbfec docs(tdd): cycle log with commit hashes and reflection (Lab 8)
- be4aca1 refactor(gradebook): reports reuse rank_students (cycle 5 refactor)
- 6337239 feat(rank): green - deterministic roll_no tie-break
- 7310b4b test(rank): red - identical average+name ordered by roll number
- 0f8a00c feat(rank): green - tie-break on name (case-insensitive)
- b06555f test(rank): red - identical averages broken alphabetically by name
- 2b59c30 refactor(rank): simplify _rank_key to average-only until cycle 4 (keeps red step honest)
- 987ac2c refactor(rank): extract _rank_key sort tuple (Lab 8 cycle 3 refactor)
- f097df7 feat(rank): green - sort by average descending
- d8dc878 test(rank): red - students ordered by average descending
- 73196e3 feat(rank): green - return roster students for single-student case
- 0ecd790 test(rank): red - single student roster returns that student
- 7371065 feat(rank): green - stub rank_students returning []
- 044c734 test(rank): red - empty roster returns empty list
- 828082b refactor(gradebook): remove premature rank_students to rebuild it test-first (Lab 8 prep)
- b45c4c1 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- d7a03fa test(unit): fixtures, mocked IO, consolidated sweep, notes (Lab 7)
- 13e2921 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `feature/percentile-review` (PR #20) — 35 commit(s)

- 71693f6 fix(gradebook): percentile off-by-one, docstring, and tests (review of #20)
- 17e0684 feat(gradebook): percentile() implementation (Lab 9 review candidate)
- 0fd3271 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 58bbfec docs(tdd): cycle log with commit hashes and reflection (Lab 8)
- be4aca1 refactor(gradebook): reports reuse rank_students (cycle 5 refactor)
- 6337239 feat(rank): green - deterministic roll_no tie-break
- 7310b4b test(rank): red - identical average+name ordered by roll number
- 0f8a00c feat(rank): green - tie-break on name (case-insensitive)
- b06555f test(rank): red - identical averages broken alphabetically by name
- 2b59c30 refactor(rank): simplify _rank_key to average-only until cycle 4 (keeps red step honest)
- 987ac2c refactor(rank): extract _rank_key sort tuple (Lab 8 cycle 3 refactor)
- f097df7 feat(rank): green - sort by average descending
- d8dc878 test(rank): red - students ordered by average descending
- 73196e3 feat(rank): green - return roster students for single-student case
- 0ecd790 test(rank): red - single student roster returns that student
- 7371065 feat(rank): green - stub rank_students returning []
- 044c734 test(rank): red - empty roster returns empty list
- 828082b refactor(gradebook): remove premature rank_students to rebuild it test-first (Lab 8 prep)
- b45c4c1 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- d7a03fa test(unit): fixtures, mocked IO, consolidated sweep, notes (Lab 7)
- 13e2921 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `feature/rank-students-tdd` (PR #19) — 32 commit(s)

- 58bbfec docs(tdd): cycle log with commit hashes and reflection (Lab 8)
- be4aca1 refactor(gradebook): reports reuse rank_students (cycle 5 refactor)
- 6337239 feat(rank): green - deterministic roll_no tie-break
- 7310b4b test(rank): red - identical average+name ordered by roll number
- 0f8a00c feat(rank): green - tie-break on name (case-insensitive)
- b06555f test(rank): red - identical averages broken alphabetically by name
- 2b59c30 refactor(rank): simplify _rank_key to average-only until cycle 4 (keeps red step honest)
- 987ac2c refactor(rank): extract _rank_key sort tuple (Lab 8 cycle 3 refactor)
- f097df7 feat(rank): green - sort by average descending
- d8dc878 test(rank): red - students ordered by average descending
- 73196e3 feat(rank): green - return roster students for single-student case
- 0ecd790 test(rank): red - single student roster returns that student
- 7371065 feat(rank): green - stub rank_students returning []
- 044c734 test(rank): red - empty roster returns empty list
- 828082b refactor(gradebook): remove premature rank_students to rebuild it test-first (Lab 8 prep)
- b45c4c1 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- d7a03fa test(unit): fixtures, mocked IO, consolidated sweep, notes (Lab 7)
- 13e2921 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `fix/bva-boundary-defect` (PR #17) — 14 commit(s)

- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `fix/issue-7-empty-average` (PR #13) — 6 commit(s)

- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `fix/issue-8-negative-score` (PR #14) — 8 commit(s)

- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `fix/issue-9-duplicate-roll` (PR #15) — 9 commit(s)

- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `test/coverage-100-gate` (PR #22) — 42 commit(s)

- 3358bd3 test(coverage): close gap to 100% line/branch; enforce --cov-fail-under=85 (Lab 11)
- 0a32852 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 0dca4ab feat(sonar): sonar-project.properties + triage docs; static-analysis cleanup (Lab 10)
- c356c8d fix(gradebook): eager writelines(list) so content is mock-verifiable; fix test assertion
- 239083d test(persistence): assert writelines() after static-analysis refactor (fixes Lab 10 pre-scan regression)
- 4c41ac1 refactor(gradebook): static-analysis cleanup (ruff: import order, __all__ sort, write-loop, unused import) - Lab 10 pre-scan
- 9ae0d04 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 71693f6 fix(gradebook): percentile off-by-one, docstring, and tests (review of #20)
- 17e0684 feat(gradebook): percentile() implementation (Lab 9 review candidate)
- 0fd3271 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 58bbfec docs(tdd): cycle log with commit hashes and reflection (Lab 8)
- be4aca1 refactor(gradebook): reports reuse rank_students (cycle 5 refactor)
- 6337239 feat(rank): green - deterministic roll_no tie-break
- 7310b4b test(rank): red - identical average+name ordered by roll number
- 0f8a00c feat(rank): green - tie-break on name (case-insensitive)
- b06555f test(rank): red - identical averages broken alphabetically by name
- 2b59c30 refactor(rank): simplify _rank_key to average-only until cycle 4 (keeps red step honest)
- 987ac2c refactor(rank): extract _rank_key sort tuple (Lab 8 cycle 3 refactor)
- f097df7 feat(rank): green - sort by average descending
- d8dc878 test(rank): red - students ordered by average descending
- 73196e3 feat(rank): green - return roster students for single-student case
- 0ecd790 test(rank): red - single student roster returns that student
- 7371065 feat(rank): green - stub rank_students returning []
- 044c734 test(rank): red - empty roster returns empty list
- 828082b refactor(gradebook): remove premature rank_students to rebuild it test-first (Lab 8 prep)
- b45c4c1 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- d7a03fa test(unit): fixtures, mocked IO, consolidated sweep, notes (Lab 7)
- 13e2921 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `test/ep-suite-lab5` (PR #16) — 11 commit(s)

- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

### `test/unit-testing-lab7` (PR #18) — 16 commit(s)

- d7a03fa test(unit): fixtures, mocked IO, consolidated sweep, notes (Lab 7)
- 13e2921 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- b6e89d7 docs(bva): boundary analysis tables; fix off-by-one in add_score limit check (Fixes #12)
- 7af30e2 test(bva): boundary suite for letter_grade, score-count and name length (Lab 6)
- 15def23 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 419dd2c test(ep): equivalence-partitioning suite for letter_grade, validate_name, Roster (Lab 5)
- 8c5d5aa Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 70ebe43 fix(gradebook): reject duplicate roll numbers in roster (Fixes #9)
- 6650d37 fix(gradebook): reject out-of-range scores (0-100 inclusive) in add_score (Fixes #8)
- 9450263 Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 321f9c9 fix(gradebook): guard average() against empty score list (Fixes #7)
- af44189 docs(test): IEEE 829 test plan, 14 test cases, RTM, Lab 4 manual execution log (Lab 4)
- 97f6edf feat(gradebook): baseline Student/Roster implementation (Lab 3 defect-management baseline)
- 04c310f Merge remote-tracking branch 'origin/main' into arena/3123ce63-sqe-library-management Co-authored-by: arena-agent <297053741+arena-agent@users.noreply.github.com>
- 3cb35ba chore: keep workflows/ and screenshots/ directories in the tree
- 54a8236 chore: initial project structure and SQE scaffolding (Labs 1 & 2)

## Why `main` shows fewer commits — and why that is correct

Squash-merging is the required Lab 2 workflow: each PR lands as exactly one commit on `main`, keeping history linear. The granular work lives on the lab branches — for example Lab 8's TDD branch alone carries the ordered red → green → refactor commits. Raw commit counts on `main` alone understate this; across all refs the repository has **75 unique commits**.

Live graph: `git log --graph --oneline --all`.
