# Sub-plan: The Coverage Map and its checker

**plan-id:** 32  ·  **task-id:** 32.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 

**After this you can:** run `check-coverage-maps` on sample layers, watch it catch a missing Check, an unlisted test and an edited history row, and ask it what became of a plan.
**Worth attacking:** every later plan and the Layer View rely on the map's shape and on the checker's "history only added to" rule.

## Goal
Write the fixed shape of a Coverage Map and of the Layer File as two templates, and `check-coverage-maps`, which proves that a one-set layer's maps match its real Checks and that history was only added to, and answers `--plan`, `--task` and `--check`.

## Why
- **Why the user wants this:** Checks filed by plan go stale when later plans change them, with no way to manage them, and the user wants to see everything about one part of the project together and trace every plan.
- **Why this result:** one set that describes today, with plans as labels and a history only ever added to ([How are Checks organised over time?](https://github.com/rosscarmen71/cross-stack/issues/41)).
- **Why this approach:** a map can drift from its Checks, so something has to confirm they match (ADR 0023). A fixed Markdown shape can be read by the Layer View and by a person (ADR 0013). Reading the Layer File's `List all` command keeps the checker free of any one framework.

## Out of scope
- Changing `/cross-verification`'s steps (32.2) or `/cross-execute` (32.3).
- The Layer View and the Run Record.

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies.

## Final State
The two templates and the checker exist, and the checker behaves as `demos/02-one-project-over-three-plans.spec.md` says, on any framework that has a `List all` command.

### Final Verification
- `plan/plan-32/task-1-demos/01-the-checker.spec.md`: every rule, example and sample layer the checker is tested on. Made with the spec playbook.
- The templates match the shapes in `demos/02-one-project-over-three-plans.spec.md`, Rules 2 and 3, word for word.
- On each sample layer in `test/fixtures/plan-32/layers/`, the checker gives the exit code and the `✗` lines of the spec's table.
- `--plan`, `--task` and `--check` print what slide 6 of demo 02 shows, on the `booking` sample layer.
- The checker uses the Python standard library only and writes no file. (Must-have 4, Must-have 2)

## Current Delta
- `skills/cross-verification/` has no `templates/` or `tools/` folder, and nothing checks a map against its Checks.

## How
- One script, `skills/cross-verification/tools/check-coverage-maps`, executable, with `#!/usr/bin/env python3`, like `tools/show-plan`. It runs `List all` with the verification home's project root as its folder, and reads the base version of each map with `git show <base>:<path>`, where `<base>` defaults to `git merge-base HEAD <main branch>`. Outside git, or for a map new since the base, the history rule passes.
- Sample layers are small folders with a Layer File whose `List all` is `cat checks.txt`, so the Checks of this Task run without any real framework.
- Ordinary Checks, filed the old way in `test/plan_32/` and `test/plan-32-coverage.md`.

### How out of scope
- Guessing a Check's Area. The checker only reports.

## Context
- [order] First of three Tasks. 32.2 and 32.3 use the templates and the checker.

## Other Specs
- The sample layers: `booking` (passes), `missing-check`, `unlisted-test`, `edited-history`, `reordered-history`, `deleted-history-row`, `deleted-without-row`, `missing-column`, `two-maps-one-check`, `committed-history-edit` (the edit is already committed after the base, and still fails), `new-map` (passes, no base version). Each failing one fails for exactly its one reason.
