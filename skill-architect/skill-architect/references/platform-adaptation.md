# Platform Adaptation Guide

## Portable core

Keep the skill's mission, workflow, decision rules, input/output contract,
safety boundaries, and acceptance criteria platform-neutral where possible.

## Platform-specific layer

Before packaging, verify the current target platform's:
- metadata schema and required fields;
- folder and file naming rules;
- reference-file loading behavior;
- script execution support and permissions;
- tool/API declaration mechanism;
- context and file-size limits;
- installation and invocation method;
- security and data-handling constraints.

Do not assume that a generic `SKILL.md` package is directly installable on
every platform. Create an adapter note or platform-specific entry file when
needed, and label any unverified requirement.

## Tool honesty

Only describe tools that are available in the target runtime. If no runtime
tool is available, produce implementation guidance and mark execution tests
NOT RUN.
