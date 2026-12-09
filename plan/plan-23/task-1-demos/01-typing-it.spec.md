# Spec: Typing it

## Behaviors
- **Given** a test home folder with the stack installed, **when** the user types `/principle-work-like-a-professional <request>`, **then** the reply lists what a top professional in that field would do that the request doesn't ask for, the best source to follow, and what would prove it works, and asks which they want.
- **Given** a request about a screen, a bug or a test, **then** the professional named fits the field: a designer, a debugger, a testing expert.
- **Given** no trusted source is found, **then** the reply says it is guessing.

## Rules
- The request is never rewritten.
- Every source named exists and says what is claimed.

## Not shown in the demo
- The answers are made up. Which sources are named will differ.
