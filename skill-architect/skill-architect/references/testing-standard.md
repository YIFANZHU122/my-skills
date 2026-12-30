# Testing Standard

## Test levels

### Static checks
Can verify structure, required metadata, file presence, references, links,
syntax, and deterministic script behavior. Static checks cannot prove that a
model will follow instructions correctly.

### Behavioral tests
Run the generated skill in its intended model/runtime using defined inputs.
Capture the actual output or execution evidence. Model behavior may vary, so
repeat important tests where practical.

### Human acceptance
A user reviews whether the result is useful and aligned with their intended
workflow. This is separate from technical test status.

## Test case quality

Every test should have a unique ID, clear setup/input, observable expected
behavior, forbidden behavior, pass criteria, priority, and method.

Avoid subjective pass criteria such as "good answer". Replace them with
observable conditions, for example: "asks for the missing date before claiming
a reservation is available."

## Status rules

- PASS: evidence meets all pass criteria.
- FAIL: observed behavior violates a pass criterion.
- BLOCKED: execution could not proceed because of an external dependency.
- NOT RUN: no execution occurred.
- INCONCLUSIVE: evidence is insufficient.
- RED: one or more mandatory tests failed or required implementation is absent.
- YELLOW: incomplete/blocked/inconclusive or partial results.
- GREEN: all mandatory tests executed and passed.

Never convert BLOCKED, NOT RUN, or INCONCLUSIVE into PASS.
