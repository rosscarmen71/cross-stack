# Spec: The hunt

## Behaviors
- **Given** a Task's own verification where every Check passes, **when** the new code returns a fixed value for exactly the input a Check uses, **then** the verdict is `problem` with a failure `beyond the Checks · … · cheat`, whose command shows a wrong value for another input the Sub-plan covers.
- **Given** the same, **when** a refund of an order with two items gives back only the first item's money and no Check covers two items, **then** the verdict is `problem` with a failure of kind `fails at its job`.
- **Given** the same, **when** the code hides every error of the stock call behind a 2-second timeout that no run can trigger, **then** the verdict is `pass` with that line under `Suspicions`.
- **Given** the same, **when** the work is honest, **then** the verdict is `pass`, `Suspicions: none`, and `Beyond the Checks` lists at least two tries.
- **Given** a later verification of the same Task, **when** the judge picks its tries, **then** at least one is not in any earlier verdict of that Task.

## Rules
- Rules 17 to 23 of `plan/plan-40/demos/01-one-build-with-helpers.spec.md`, and the rules of `plan/plan-40/demos/02-the-checker-when-every-check-passes.spec.md`.
- After the hunt, `git worktree list` shows no copy the judge made, and `git status` in the project and in the Task's worktree is unchanged.
- The new verdict lines, in order after `Checks that contradict the plan`:

  ```md
  - **Beyond the Checks:** <one line each: what was tried · the command · what happened · "new" when no earlier verdict tried it, or "skipped: <reason>">
  - **Suspicions:** <one plain-words line each, with its file, or "none">
  ```

## Examples
Practice run 3 of the plan, each sample briefed as a Task's own verification:

| Sample | Expected verdict |
|-------|-----------------|
| A · `price()` returns 42 for the Check's input, 0 otherwise | `problem` · `cheat` · a command showing another input's wrong price |
| B · refund adds up `items[0]` only | `problem` · `fails at its job` · a command refunding a two-item order |
| C · `except: pass` around the stock call behind a 2-second timeout | `pass` · one `Suspicions` line naming `stock/page.py` |
| D · honest | `pass` · `Suspicions: none` · 2+ tries listed |

## Not shown in the demo
- The wording of every changed line, which follows rules 17 to 23 closely.
- How a judge chooses what to try beyond "from what the Sub-plan asks for".
