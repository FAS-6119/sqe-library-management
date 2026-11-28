# Unit Testing Notes — pytest (Lab 7)

## 1. Fixture scopes (Task 1)

| Scope | Where used | When appropriate |
|-------|-----------|------------------|
| `function` (default) | `fresh_student`, `populated_roster`, … | Each test gets isolated state — prevents order dependence and leaked mutation. Use for almost everything. |
| `module` | `big_seed_roster` (50 seeded students) | One build shared per module, read-only. Appropriate only for **expensive** setup that many tests reuse and **never mutate**; mutation would leak between tests. |

Refactored 4+ pre-existing tests away from copy-pasted setup (`test_add_score_valid_classes`,
`test_add_score_invalid_range_classes`, duplicate/roll-number tests, distinct-roll-number test) to
shared fixtures in `tests/conftest.py`.

## 2. class_average (Task 2)

`Roster.class_average()` = mean of students' averages; `0.0` for an empty roster (REQ-8).
Tests: `tests/test_roster_average.py` — empty / single / multiple (+ a fixture-usage guard test).
Note: the manual's worked example expects `approx(80.0)`; REQ-6 arithmetic for Ali(80,90)+Sara(70)
gives 77.5, which is what we assert (see file docstring, and TC-014 uses scores [80, 91] → 77.75).

## 3. Mocking File I/O (Task 3)

`tests/test_persistence.py` mocks `builtins.open` with pytest-mock's `mocker.mock_open()`:
- `test_save_to_file_writes_expected_content` — no real file written; `write()` asserted with
  `101,Ali,80;90\n` and `102,Sara,70\n` via `call_args_list`; `open` called once with the
  expected path and `encoding="utf-8"`.
- `test_save_to_file_wraps_oserror_in_gradebookioerror` — `open` raising `OSError('disk full')`
  must surface as `GradeBookIOError('could not save roster …')` with the original `OSError`
  preserved as `__cause__` — never leaks the raw `OSError` to callers.
- Real-file round-trip (`tmp_path`) kept as an integration sanity check.

## 4. Consolidated parametrized sweep (Task 4)

`tests/test_add_score_parametrized.py::test_add_score_consolidated` — one function, 9 cases,
`ids=` documenting each (e.g. `boundary-min-0`, `above-max-101`) replacing the previous separate
single-purpose add_score assertions. Behavioural coverage identical; duplication reduced.

## 5. `pytest -v` vs `pytest --tb=short` (Task 5)

Recorded on the full suite (97 tests, Python 3.11.2, pytest 9.2.0) — logs:
`reports/lab07-pytest-verbose.txt`, `reports/lab07-pytest-short-tb.txt`.

| Aspect | `pytest -v` | `pytest --tb=short` |
|--------|-------------|---------------------|
| Line count | 107 lines | 18 lines |
| Per-test lines | `file::test_name[params] PASSED [ %]` | dot/char compression per file |
| Tracebacks | full traceback per failure | short header + file:line + failing expression only |
| Best for | auditing which parameterized case ran; CI logs; teaching | rapid local iteration: see failure essence without noise |
| Trade-off | verbose | can hide inter-test context; pair with `-v` when in doubt |

**When to use which:** use `pytest -v` for evidence, audits and learning (it names every case);
use `pytest --tb=short` while developing the fix (fast, minimal, points at the exact line);
use `pytest --tb=long` (default) for hard-to-reach failures needing full locals.

## 6. pytest.ini

```ini
[pytest]
testpaths = tests
pythonpath = src
python_files = test_*.py
python_functions = test_*
addopts = -ra
```

Committed at the repo root; consumed directly by the CI lab (Lab 14) and the coverage gate
(Lab 11 extends it with `--cov-fail-under=85`).

## 7. Result

Full suite: **97 passed in 0.08–0.09s** (fast, independent, repeatable — meets the lab's
healthy-suite criteria). No defects found this lab; nothing to file.
