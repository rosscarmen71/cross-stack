# Sub-plan: Builder Tests have a home

**plan-id:** 35  ·  **task-id:** 35.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 

**After this you can:** run `/cross-verification` on a sample project and find its Builder Tests place and command, and feed the hook sample calls and watch a builder write and run its tests while every Check stays refused.
**Worth attacking:** the hook is the only thing that keeps a builder from seeing the Checks, and this Task opens a door in it.

## Goal
`/cross-verification` picks and records where a project's Builder Tests live and the command that runs only them, and proves that command runs no Check. The hook lets a builder run that command and still refuses every Check, in both layouts.

## Why
- **Why the user wants this:** both kinds of test, because each catches what the other misses ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)). The builder can only write tests if it has somewhere to keep them that it may open.
- **Why this result:** where the builder's own tests are kept, so that it can write them and still not see the hidden ones, was left open in that ticket.
- **Why this approach:** the place a project already keeps fast tests is where a builder would look first, as `tdd` does. One plain folder is the fallback, because a project filed by plan hides the whole verification home.

## Out of scope
- When Checks are written (35.2), and what the builder and judge do with Builder Tests (35.3).
- Moving any existing tests into the Builder Tests place.

## Permissions
- Old Checks that freeze the text of a skill, hook or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies.

## Final State
The Builder Tests place and its command are recorded the first time `/cross-verification` builds a layer that has none, in both layouts, and the hook behaves as slide 6 of `demos/01-one-run-task-by-task.slides.html` shows.

### Final Verification
- `plan/plan-35/task-1-demos/01-the-place-and-the-hook.spec.md`: every rule and sample call. Made with the spec playbook.
- Rules 8 to 11 of `demos/01-one-run-task-by-task.spec.md`, word for word.
- On the sample projects in `test/fixtures/plan-35/projects/`, `/cross-verification` records the place the spec's table gives, and the two lines in the right file.
- `templates/layer.md` has `**Builder tests:**` and `**Run builder tests:**` after `**Evidence:**`, and plan 32's `check-coverage-maps` still passes on a Layer File with them. (Must-have 1)
- Each sample call in the spec gets the answer the spec gives, from the hook, in a one-set and an old-layout sample project. (Must-have 1)

## Current Delta
- `skills/cross-verification/SKILL.md` step 1 (L58–67) picks the verification home and the Evidence folder only.
- `playbooks/from-scratch.md`, `from-existing.md` and plan 32's `one-set.md` know nothing of Builder Tests. `one-set.md` sorts every unlisted test in as `by hand`.
- `agents/hooks/guard-verification-layer.py` L91–109 reads only paths and `command:` lines. L225–227 refuse any command containing a `command:` line.

## How
- `/cross-verification` step 1 gains one item: pick the Builder Tests place by rule 8, unless the Layer File or the newest `plan-<id>-coverage.md` already names one. Write the two lines (rule 9). Run the command and confirm that no Check ran (rule 10). If one did, narrow the command, never the Checks.
- `one-set.md`'s sorting step skips the Builder Tests place, and the `List all` command it writes never prints a Builder Test.
- The Verification Handler's summary lists the `builder-tests:` command beside the layer's paths, so `/cross-execute` can write it into `verification-layer-paths.txt`.
- The hook reads `builder-tests: <command>` lines. In the Bash branch, for a builder or a runner only, a command that starts with one of them skips the `command:` substring test only. For the Execution Agent, a builder-tests command counts as a `command:` line, so it is refused. The path-token test still runs for every builder command. The layer test in the write branch runs before the file-list test, as today.
- Ordinary Checks, filed the old way in `test/plan_35/` and `test/plan-35-coverage.md`, with sample projects and sample `verification-layer-paths.txt` files under `test/fixtures/plan-35/`.

### How out of scope
- Any other change to the hook's rules.

## Context
- [order] First of three Tasks. 35.2 and 35.3 use the place and the hook.

## Other Specs
- The sample projects: `next-to-code` (TypeScript files with `*.test.ts` beside them and a `test/` verification home: place `src/**/*.test.ts`), `python-old-layout` (a copy of an old per-plan layout: place `builder-tests/`), `python-one-set` (place `builder-tests/`), `go-next-to-code` (`_test.go` files: place `**/*_test.go`).
