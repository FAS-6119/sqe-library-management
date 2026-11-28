# Code Review Checklist — GradeBook (Lab 9, Task 1)

Checklist applied to every PR in this repository. ≥ 2 checkpoints per category, ≥ 10 total.

## A. Correctness
- [ ] A1. Logic does what the linked issue/requirement states (REQ IDs referenced in the PR body).
- [ ] A2. Edge cases handled explicitly: empty inputs, single element, boundary values (0/100, 6/7 scores, 50/51-char names).
- [ ] A3. Off-by-one risk reviewed at every comparison (`<` vs `<=`) — the Lab 6 #12 defect was exactly this.
- [ ] A4. Error paths raise domain errors (`ValueError`/`GradeBookIOError`), not bare exceptions; no swallowed exceptions; no bare `except:`.
- [ ] A5. Numeric semantics: division guarded against empty denominators; float comparisons use `pytest.approx` in tests.

## B. Tests
- [ ] B1. New/changed behaviour is covered by tests that FAIL without the change (red first where feasible).
- [ ] B2. Tests assert values, not implementation details (return types, exact numbers, exception types — not call internals unless mocking IO).
- [ ] B3. Edge/error paths tested, not just happy path; boundary values present.
- [ ] B4. Suite is green locally before review; no skipped/xfail without a linked issue.

## C. Readability
- [ ] C1. Names say what things are (`rank_students`, `_rank_key`); no unexplained abbreviations.
- [ ] C2. Functions are small and single-purpose; no dead code; comments explain *why*, not *what*.
- [ ] C3. Formatting consistent (4-space, trailing newline, line length ≲ 100); imports tidy — no unused imports.

## D. Design
- [ ] D1. Fits the existing architecture (library layer in gradebook.py; API/UI layers consume it — no leaking concerns).
- [ ] D2. No needless duplication — shared logic extracted (e.g. `_rank_key`, `_has_roll_no`).
- [ ] D3. Public API surface unchanged unless the PR intends it; exports updated in `__init__.py` deliberately.
- [ ] D4. Magic numbers are named constants (`MAX_SCORES`, `GRADE_A_CUTOFF`, …).

## E. Risk
- [ ] E1. No secrets, tokens, or credentials committed (`.env*`, `*.pem`, API keys) — check the diff.
- [ ] E2. No unguarded I/O; file failures wrapped as `GradeBookIOError`.
- [ ] E3. Backwards/behavioural compatibility considered; migrations or deprecations noted in the PR body.
- [ ] E4. Performance sanity: no O(n²) where n is unbounded (roster ≤ 1000 students is fine).

---

## Review Retrospective (Lab 9, Task 5)

**Which checklist item caught the most valuable issue?** **A3 (off-by-one at comparisons)** — in the
`percentile()` review PR it caught the division-by-`total` instead of `total − 1`, which visibly
under-counts the top student's percentile. Every prior defect this project (issue #12, and the Lab 6
root-cause pattern) came from the same class of bug: an inclusive/exclusive boundary collapsed by
one. Conversely **B1 (tests must fail without the change)** forced an edge-case test (1-student
roster) that would have shipped a silent `0/0` crash.

**Checklist item I would add for next time:** **B5 — "PR description states the *failure mode* of the
bug being fixed and how the test reproduces it."** On solo projects the author is also the reviewer;
forcing a written failure-mode forces the reviewer-mind to re-derive the bug instead of pattern-matching
the fix. Also worth adding: **E5 — "datetime/locale sensitivity of any new comparison or parse"** after
near-misses with float rounding earlier in the series.

**Lessons learned:** (1) Inline review with a concrete suggested-change block is the fastest way to
align on an exact edit — accept it verbatim, verify, move on. (2) 'Request changes' as a state is
valuable even on solo work: it makes the fix-forward loop explicit and auditable. (3) A flawed-PR
exercise is humbling — writing a bug on purpose makes you weirdly more careful about the ones you
don't notice.
