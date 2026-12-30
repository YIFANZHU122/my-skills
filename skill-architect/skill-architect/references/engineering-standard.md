# Skill Engineering Standard

## Design dimensions

Evaluate each generated skill against these dimensions, scaling depth to task
complexity:

1. Purpose and measurable outcome.
2. Intended users and scenarios.
3. Trigger and non-trigger conditions.
4. Scope, exclusions, and authority boundaries.
5. Inputs, validation, and assumptions.
6. Outputs and acceptance criteria.
7. Workflow, branches, and stop conditions.
8. Tool selection, permissions, and failure handling.
9. Knowledge and progressive disclosure.
10. Examples that demonstrate decisions and edge cases.
11. Safety, privacy, and prompt-injection resilience.
12. Verification and uncertainty handling.
13. Evaluation, regression tests, and maintenance.
14. Platform compatibility and packaging.

## Minimal sufficient architecture

Do not force all dimensions into separate files. A small skill may be a single
instruction file plus a README and tests. Add references, scripts, or workflow
documents only when they materially improve reliability or maintainability.

## Quality principles

- Define observable behavior rather than vague aspirations.
- Prefer explicit decision rules to repeated role adjectives.
- Distinguish facts, assumptions, estimates, and recommendations.
- State what to do when inputs or tools are missing.
- Avoid guarantees about outcomes outside the skill's control.
- Keep instructions internally consistent.
- Keep examples representative, not merely idealized.
- Make critical actions and permissions explicit.
