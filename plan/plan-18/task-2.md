# Sub-plan: Templates for five Output Types

**plan-id:** 18  ·  **task-id:** 18.2  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 18.1

## Goal
Give `answer`, `options`, `principles`, `explanation` and `examples` their own output template, each able to show camps.

## Why
- **Why the user wants this:** The user often decides what to build and wants to compare it with what is normal. Many topics have a few common approaches rather than one best practice.
- **Why this result:** Every item the reader has to judge comes with text, because fields alone do not explain why.
- **Why this approach:** Separate files let the user open and read each layout on its own (ADR 0020).

## Out of scope
- `best-practices` (18.3), `standards` (plan 11) and `prototypes` (plan 4).
- How each type searches.

## Permissions
- Never run `/cross-research` or start `cross-research-chef`, in a Check, a demo or an Evidence run, until the user says it is ready.
- Never create, change or delete `skills/cross-research/playbooks/conjure-prototypes.md`.

## Final State
Five template files exist, and the matching playbooks point to them. A report of each type reads like its sample.

### Final Verification
- `plan/plan-18/task-2-demos/01-sample-reports.html` (+ `01-sample-reports.spec.md`). One question answered in all five types, as plain Markdown. Made with the `interactive-prototype` playbook.
- `plan/plan-18/demos/02-output-templates.slides.html`, the slides for these five types. Where a slide and a sample differ, the sample wins.
- `skills/cross-research/playbooks/templates/{answer,options,principles,explanation,examples}.md` exist, and each lays out the parts its sample shows, in order.
- The `## Output Shape` of each of the five playbooks is one line that points to its template.
- Each template says what changes when the Kind is not SCHOOLS OF THOUGHT.
- The report checker passes every sample and fails each broken copy listed in the spec.
- `## When To Use` and `## Steps` of the five playbooks are unchanged, except for lines that contradict the new layout.

## Current Delta
- `skills/cross-research/playbooks/templates/` does not exist.
- Each playbook holds its layout, counts and closest-fit rule inline under `## Output Shape`, with no Kind line, camps or explanation text.

## How
- Move today's counts and closest-fit rule into the template, so that nothing is lost.
- Write each template as a layout with placeholders, followed by its rules.
- Change lines in `## Checks` only where they contradict the template.

### How out of scope
- The shared rules on sources, confidence and word caps. They stay in the scope playbooks (ADR 0009).

## Context
- [scope] The user wants an output template for every Output Type, not only best-practices.

## Other Specs
- The files in `task-2-demos/samples/` are the fixed good samples for the report checker.
- The Checks in `test/plan_5/test_task_2_conjure.py` pin the old layouts. A Verification Handler updates them.
