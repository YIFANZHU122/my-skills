# Skill Architect

A guided, platform-aware meta-skill that helps beginners design, build, test,
and package reusable AI skills.

## What it does

1. Interviews the user in plain language.
2. Clarifies goals, scope, boundaries, inputs, outputs, tools, and edge cases.
3. Produces a requirements specification and architecture blueprint.
4. Defines acceptance tests before implementation.
5. Generates a skill project adapted to the chosen platform.
6. Performs available static and behavioral validation.
7. Repairs failures and runs regression tests.
8. Requests user acceptance and packages the deliverable.

## Important testing promise

RED / YELLOW / GREEN are evidence states, not decorative labels:

- RED: executed mandatory tests failed, or a required element is demonstrably
  missing. For a brand-new unimplemented skill, use `RED / NOT IMPLEMENTED`;
  this is not a claim that a runtime test was run.
- YELLOW: tests are blocked, not run, inconclusive, or partially passed.
- GREEN: all mandatory tests were actually executed with suitable methods and
  passed.

Never report simulated or desk-checked behavior as a live runtime test.

## Installation

This project is intentionally platform-neutral at its core. Install or import
it using the target platform's supported skill mechanism. Some platforms
require specific metadata, directory conventions, tool declarations, or
packaging. Verify those requirements before deployment.

## Suggested first use

Tell Skill Architect what you want your skill to accomplish, in ordinary
language. It will interview you progressively. It will not generate the final
skill until the core requirements, architecture, and test plan are confirmed.

## Project map

- `SKILL.md`: main operating instructions.
- `references/`: design standards and platform adaptation guidance.
- `workflows/`: phase-specific process details.
- `templates/`: reusable specification and test artifacts.
- `examples/`: sample test design.
- `tests/`: this project's own smoke tests.
- `scripts/`: deterministic structural validation.

## Limitations

This package does not itself provide a universal runtime, model evaluator,
browser, file system, or API credentials. Behavioral tests require a target
platform/runtime that can execute the generated skill. Without that, the
architect must report tests as not run or simulated.
