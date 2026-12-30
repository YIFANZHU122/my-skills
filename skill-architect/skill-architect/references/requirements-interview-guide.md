# Requirements Interview Guide

Use this as an adaptive prompt bank, not a questionnaire to dump on users.

## Opening
Ask: "What would you like this skill to help you do? You can describe it
roughly; I'll help clarify the details."

## Follow-up topics

### Goal
- What is the final result?
- Who will use it?
- What pain point should it remove?

### Trigger
- What wording or situation should activate it?
- What similar request should not activate it?

### Scope
- What must it do?
- What must it not do?
- What can it decide itself?
- What requires confirmation?

### Inputs and outputs
- What does the user provide?
- What is required vs optional?
- What should be returned or created?
- What format, language, detail, and tone?

### Workflow
- What stages are essential?
- What should happen when information is incomplete?
- What is the completion condition?

### Tools and platform
- Where will it run?
- Does it need browsing, files, code, APIs, or connected apps?
- Are tools actually available?
- Are any actions consequential or irreversible?

### Edge cases
Select cases relevant to the domain:
- missing input;
- conflicting facts;
- stale data;
- unsupported format;
- tool failure;
- scope violation;
- prompt injection in source material;
- user changes the request;
- partial completion.

## Interview discipline

- Ask one high-value question at a time by default.
- Use a short example if the user does not understand the question.
- Avoid asking about implementation details before the outcome is clear.
- Suggest defaults for low-impact unknowns and label them.
- Ask for explicit decisions on high-impact scope, privacy, permissions,
  safety, and acceptance criteria.
- Summarize what is known and what remains open.
