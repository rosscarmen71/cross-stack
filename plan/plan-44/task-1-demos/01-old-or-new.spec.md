# Spec: Telling old problems from new ones

The detail behind slides 2, 3 and 10 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.slides.html`. Rules 1 to 9, 25, 29 to 31 and 33 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.spec.md` hold; this file adds the exact places and forms. A spec is the demo here because the change is agent and playbook text with nothing to click; slides 3 and 10 and demo 03 are its pictures.

## Behaviors

- **Given** a `baseline.md` with `existing` Checks marked `fail`, **when** step 2.4 is done, **then** the Execution Agent starts a fresh judge briefed `old problems at the start` with those Checks, saves its verdict as `verdicts/old-problems-start.md`, and writes one line per old problem in `old-problems.md` before it writes the queue file.
- **Given** a `baseline.md` whose only failing Checks are `guard` or `new`, or Checks of a plan that is not finished, **when** step 2.4 is done, **then** no judge is started for old problems and no `old-problems.md` is written.
- **Given** a failing Check, **when** the judge investigates it, **then** its failure block in the verdict has `old: no`, or `old: yes` with the proof command, its output, the kind and `needed`.
- **Given** a failing Check that the judge cannot show failing on the Baseline commit, **when** it classifies it, **then** it is `old: no` and is handled as a `problem` by plan 42's fix loop.
- **Given** a Task's own verification whose only failures are `old: yes · needed: no`, **when** the judge replies, **then** the result is `pass with old problems`, and the builder merges or opens its PR as for a pass.
- **Given** a builder report with `**Old problems:**` lines, **when** the Execution Agent reads it, **then** each new cause is added to `old-problems.md`, and one already there is not added twice.
- **Given** an old problem with `needed: yes`, **when** it is written to the log, **then** the Execution Agent writes a `needs-human` record of kind `your choice` about it and adds it to the ship entry's `waits-for` (until Tasks 44.2 and 44.3 give each kind its own way).
- **Given** a final verification whose only failures are old problems with `needed: no`, **when** the judge replies, **then** the entry is `done`, and the Plan PR's `## Bad news` starts with one `Not checked:` line per old problem, in the order of `old-problems.md`.
- **Given** a Task PR whose own verification passed with old problems, **when** it is opened, **then** its `## Bad news` has their `Not checked:` lines after any `Major change made without you:` line.
- **Given** a finished run, **when** the Execution Agent reports, **then** the report's first lines after the goal are the `Not checked:` lines, followed by the list of every `old-problems.md` line.

## Rules

1. **`cross-judge-chef` gains a section `## Old problems`,** after its Steps, holding rules 1 to 6 and 33 of the plan's spec in its own words, and pointing to `skills/cross-execute/playbooks/old-problems.md` for what happens next. Its step 7 ("Classify every failure") gains one sentence: "Then decide whether it is old, as `## Old problems` says." Its step 1's throwaway worktree is reused for the Baseline commit, at `<project root>/.cross-worktrees/verify-<entry id>-base`, and removed in step 10.
2. **The brief "old problems at the start".** When the brief says so, the judge runs only the listed Checks on the Baseline commit, twice each, and returns the verdict with every failure classified. Nothing is excused, and nothing is `expected: unfinished work`.
3. **Verdict format** (`handle-verification.md`, "Verdict Format", after plans 34, 36 and 42): each failure block ends with `· old: no` or `· old: yes · proof: <command> → <output, at most 5 lines> · kind: <old bug | bad Check | can't run> · needed: <yes | no> · <why>`. A new line after `Failures`: `- **Old problems:** <one per cause: kind · needed: yes|no · the Checks · the cause or the outside reason, or "none">`. `Result` gains `pass with old problems`.
4. **`playbooks/old-problems.md`** is created with `When To Use` ("whenever a verdict or a builder's report names an old problem, and at step 2.5"), `Description` (the one question, and the table of slide 2), and these steps for the Execution Agent: `At The Start` (rule 7 of the plan's spec), `The Log` (rule 8), `Later` (rule 9), `What Happens To Each` (here only: `needed: no` → `not checked`; `needed: yes` → the `your choice` record above), and `Finishing` (rules 25, 29 and 30). Tasks 44.2 and 44.3 fill in `What Happens To Each`.
5. **`/cross-execute` step 2.5,** "Look at old problems", one paragraph pointing to the playbook's `At The Start`. Step 3.1.7's sentence about the final verification and the ship entry gains: "and the ship entry also waits for every entry and record the playbook names for a `needed: yes` old problem". Step 4.4's report list gains, first after the goal, "the `Not checked:` lines and every line of `old-problems.md`".
6. **`handle-task.md` step 4.5** gains `**Pass with old problems**` beside `Pass`, and step 5.2's "nothing is excused, so every failure is a `problem`" gains "except old problems the plan doesn't need, which the verdict lists". Step 5.4's report gains, after `Choices made`: `- **Old problems:** <one line each from the verdict's Old problems line, or "none">`.
7. **`handle-verification.md`,** "Steps, For A Verification Entry Run By A Judge", step 3 becomes "**Pass**, or **pass with old problems**: mark the entry `done`, and give the old problems to `./old-problems.md`."
8. **`cross-execute-chef`** lists `old-problems.md` among the files only it writes, and non-negotiable 5 of `/cross-execute` names it.
9. **The `Not checked:` line** is added to plan 36's `templates/pr.md` in the `## Bad news` rows of both the Task PR and the Plan PR, with its form from rule 25 of the plan's spec, and `shipping.md` fills the Plan PR's from `old-problems.md`.
10. **Guides.** `docs/images/build.py`'s `verdict()` gains one muted node "old problem: proven on the start commit" with two edges, "needed → the plan waits" and "not needed → not checked", and `judge-decision.svg` is drawn again from it. `docs/judge-decision.md` gains one sentence under the drawing. `docs/plan-files.md` gains `old-problems.md` in the tree and the new verdict lines.

## Examples

| Situation | Result |
|---|---|
| `baseline.md`: "a profile photo uploads" `existing · fail`; the plan adds a waiting list | `verdicts/old-problems-start.md`; `- O1 · 2026-12-09 · old bug · needed: no · a profile photo uploads · src/upload.js:31 · not checked · not checked` |
| `baseline.md`: only `new` Checks fail | No judge for old problems; no `old-problems.md` |
| Task 7.1's own verification: every Target Check passes, the photo Check fails, `old: yes · needed: no` | `Result: pass with old problems`; the Task merges or opens its PR; its PR's `## Bad news` has `Not checked: a profile photo uploads · …` |
| A Check passes on the Baseline commit and fails after Task 7.1 | `old: no`; plan 42's fix loop |
| "cancelling frees the spot" fails before the run, `needed: yes` (Task 44.1 alone) | `Q<k> · O<n> · your choice`; the ship entry waits for it; no Plan PR until it is answered |
| A sample build in a test home with the photo Check failing before the run | The Plan PR opens, and its `## Bad news` starts with `Not checked: a profile photo uploads` |

## Not shown in the demo

- How each kind is then dealt with: Tasks 44.2 and 44.3 replace the interim `your choice` record for `needed: yes`.
- The judge's choice of proof command, within rule 1 of the plan's spec.
