# Test-Driven Skill Development

## Before implementation
1. Translate each confirmed requirement into observable acceptance criteria.
2. Create normal, edge, boundary, and failure tests as relevant.
3. Identify which tests are static, behavioral, or human-reviewed.
4. Confirm mandatory tests with the user.
5. Record the baseline honestly.

## Baseline
For a new skill with no implementation, record `RED / NOT IMPLEMENTED`.
Do not pretend that a test executable ran. For an existing skill, run tests
only when the target runtime is actually available.

## After implementation
1. Run static checks.
2. Run behavioral tests in the target runtime if available.
3. Record evidence and status per test.
4. Classify failures.
5. Repair narrowly.
6. Rerun failed tests and relevant regression tests.
7. Report remaining blockers.

## Avoid false greens
A test is not passed because the generated instructions say it should pass.
A test is not passed because the authoring model predicts success.
A test is passed only when observed evidence satisfies the pass criteria.
