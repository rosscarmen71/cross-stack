# Spec: A guard for a mistake made twice

The detail behind slide 7 of `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html`. Rules 29 to 33 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md` hold; this file adds the exact forms.

## Behaviors

- **Given** a builder's report after a fix, **when** the fix proved a cause, **then** the report has `**Mistakes fixed:**` with one line per cause, and the Execution Agent copies each into `plan/plan-<id>/mistakes.md`.
- **Given** a new line in `mistakes.md`, **when** an earlier line, in this file or in any other `plan/plan-*/mistakes.md`, is the same kind of mistake, **then** the Execution Agent adds one unlabeled guard entry `E<n>` that waits for nothing, and writes `guard: E<n>` at the end of both lines.
- **Given** a kind of mistake that already has a guard entry in this plan, **when** it happens a third time, **then** no second guard entry is added, and the new line gets `guard: E<n>` of the first.
- **Given** a guard entry, **when** the Execution Agent starts it, **then** it writes an empty file list for `cross-plan-<id>-guard-<n>`, and starts a fresh `cross-execute-sub-chef` with `playbooks/guard.md`, the two mistake lines, their fix commits, and the branch the run started from.
- **Given** the guard builder, **when** it knows which files its guard needs, **then** it reports `needs-files`, and the Execution Agent answers as for any repair (Task 42.2).
- **Given** a finished guard, **when** the builder proves it, **then** in a detached throwaway worktree of the commit just before the first mistake's fix the guard fails with a message that names the fix, and in one of the fix commit it passes.
- **Given** a proven guard, **when** the builder opens its PR, **then** the PR goes from `cross/plan-<id>-guard-<n>` into the branch the run started from, with the plan 36 layout, and the run never merges it in either Mode.
- **Given** a guard entry still running at the final verification, **when** the final verification starts, **then** it does not wait for the guard entry; wrap-up waits for it, so the report and the Plan PR can name its PR.
- **Given** an open guard PR, **when** a later builder of the run is started, **then** its brief has one line: `Known mistake, guard pending: <kind of mistake>`.

## Rules

1. **The report line** (`handle-task.md` step 5.4), after `Choices made`: `- **Mistakes fixed:** <one line per proven cause: kind of mistake · file:line · fix commit, or "none">`. The kind of mistake is a short plain sentence about what went wrong, not where, such as "a renamed function still had an old caller".
2. **`plan/plan-<id>/mistakes.md`** is written only by the Execution Agent (added to non-negotiable 5 and step 3.2 "One writer") and committed with `verdicts/` at wrap-up. Format, one line per mistake, only ever added to:
   `- <date> · <entry id> · <kind of mistake> · <file:line> · <fix commit>[ · guard: E<n>]`
3. **The same kind** is the Execution Agent's judgment: the two lines describe the same wrong step, so that one automatic check could catch both. Two failures with different wrong steps in the same file are not the same kind. 🟡 (agreed, but unsure)
4. **`playbooks/guard.md`**, a new Execution Playbook with `When To Use`, `Steps` and `Report` like the others:
   1. Read both mistake lines and their fix commits.
   2. Pick the highest level that works, in this order: a change of structure that makes the mistake impossible; a type; an automatic check whose error names the file, type or function to use instead; a test, which a Verification Handler writes (`./handle-task.md` step 4.1). A warning, a comment or a written rule alone is never a guard. Say why each higher level did not work. (`principle-encode-lessons-in-structure`)
   3. Ask for its files with `needs-files`.
   4. Build it on `cross/plan-<id>-guard-<n>`, started from the branch the run started from, in `.cross-worktrees/cross-plan-<id>-guard-<n>`.
   5. Prove it: in a detached throwaway worktree of the commit just before the first fix, it must fail and name the fix; in one of the fix commit, it must pass. Keep both outputs for the PR.
   6. Run the entry's own verification of the whole layer, as every code entry does.
   7. Push, and open one PR into the branch the run started from, with the plan 36 layout: `## Why` names both mistakes, `## What you'll see` shows the two proof outputs as before and after, and `## Not included` says it is separate from plan `<id>` and closing it changes nothing else. Title: `<plan id> chore(<scope>): guard against <kind of mistake>`. Never merge it.
5. **`/cross-execute` step 3.2** gains item "**A mistake made twice**" with rule 2 and 3 and the behaviors above, and "Handle An Unlabeled Entry" gains "**A guard:** the sub-agent runs `./playbooks/guard.md`".
6. **Step 3.1.7's** "The final verification waits, directly or through others, for every entry except the ship entry" excludes guard entries. Wrap-up step 4.1 waits for them.
7. **`shipping.md` and step 4.4.** The Plan PR's `## Not included` lists each guard PR as `Guard for <kind of mistake>: <PR link>, yours to merge or close`, and the run's report lists them.
8. **`cross-execute-chef`** lists `mistakes.md` among the files only it writes.
9. **`docs/when-it-asks-you.md`** gains one line: a guard PR waits for you, separate from the plan, and you may close it.
10. `/correct` does not change, and still runs only when the user types it.

## Examples

| Situation | Result |
|---|---|
| 7.1's fix: "a renamed function still had an old caller · src/cart.js:40 · a1b2"; then 7.3's fix: "a renamed function still had an old caller · src/report.js:12 · c3d4" | Guard entry E2; a check that fails when a renamed function's old name is still called; PR into `main` |
| 7.1: "price rounded before tax"; 7.3: "date shown in UTC instead of local time" | No guard: different kinds |
| An earlier plan's `mistakes.md` has "a renamed function still had an old caller", and 7.2 makes it once | Guard entry |
| The user closes the guard PR | Nothing else changes; the plan's PRs are untouched |
| The guard is a test | A Verification Handler writes it on the guard branch; the builder never sees it, and the judge's verdict on the two throwaway copies is the proof |
| Practice run 5: two Tasks, the test brief tells each builder to rename a function and leave one caller | `mistakes.md` has two lines of the same kind, one guard PR into the sandbox's `main`, proven on the old commit, the Plan PR lists it under `## Not included`, and the Plan PR opened without waiting for it |

## Not shown in the demo

- How sameness is judged: by the Execution Agent, from the cause lines. There is no fixed list of kinds.
- What a guard looks like in each language; that is the guard builder's choice.
