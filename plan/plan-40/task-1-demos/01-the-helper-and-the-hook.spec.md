# Spec: The helper and the hook

## Behaviors
- **Given** a builder's Task with a Sub-plan naming three parts that share no files and fixing their shared layout, **when** the builder reaches `handle-task.md` step 3, **then** it commits the shared layout, starts three `cross-runner-chef` agents, makes three worktrees `<task worktree>-h1` to `-h3` from that commit, and gives each a Brief with the five parts of rule 7 of demo 01.
- **Given** a helper's Return, **when** the builder reads it, **then** it runs `git diff <start>..<helper branch>`, merges with `git merge --no-ff`, removes the worktree and deletes the branch, and only then reaches its next verification point.
- **Given** a Task of one small part, **when** the builder reaches step 3, **then** it starts no helper and its report says `Helpers: none`.
- **Given** a builder that wants a big search, **when** it hands it out, **then** the agent is a `cross-runner-chef` working read-only in the builder's worktree.
- **Given** a Verification Handler that fans batches out, **when** it starts a helper, **then** the helper is a `cross-verification-chef`.

## Rules
- Rules 3 to 12 of `plan/plan-40/demos/01-one-build-with-helpers.spec.md`.
- **Hook rule.** For an agent in `SUB_AGENT_RULES`, a write target inside `.cross-worktrees/<name>-h<k>/` with no `file-scopes/<name>-h<k>.txt` is checked against `file-scopes/<name>.txt`. A worktree whose own file list exists keeps it. A worktree with neither stays unlimited by a file list, as today.
- **Every agent a builder starts** is `cross-runner-chef`, `cross-judge-chef` or `cross-verification-chef`.
- **Builder Tests:** a helper writes its part's Builder Tests in the Builder Tests Place and may run the `builder-tests:` command, as plan 35 allows `SUB_AGENT_RULES`.

## Examples
Hook sample calls, with `file-scopes/cross-plan-7-task-1.txt` holding `reports/` and `builder-tests/`, and the layer at `test/`:

| Agent · tool · target | Expected |
|-------|-----------------|
| `cross-runner-chef` · Edit · `.cross-worktrees/cross-plan-7-task-1-h1/reports/sales.py` | allowed |
| `cross-runner-chef` · Edit · `.cross-worktrees/cross-plan-7-task-1-h1/billing/tax.py` | refused: not on your entry's file list |
| `cross-runner-chef` · Read · `.cross-worktrees/cross-plan-7-task-1-h1/test/plan_7/test_sales.py` | refused: never opened by the agent doing the work |
| `cross-runner-chef` · Grep (content) · `.cross-worktrees/cross-plan-7-task-1-h1/` | refused: would show lines of the layer |
| `cross-runner-chef` · Bash · the layer's `command:` | refused: only a judge runs Checks |
| `cross-runner-chef` · Bash · the `builder-tests:` command | allowed |
| `cross-runner-chef` · Edit · `.cross-worktrees/cross-plan-7-task-1-h1/builder-tests/test_sales.py` | allowed |
| `cross-runner-chef` · Edit · `plan/plan-7/execution-queue.md` | refused: only the Execution Agent writes the plan files |
| `cross-runner-chef` · Edit · `.cross-worktrees/scratch-cross-plan-7-task-1/arena/a.py` (no file list) | allowed, as today |

Practice run 1 of the plan (Task A, three report pages):

| What is looked at | Expected |
|-------|-----------------|
| Agent types the builder of Task A started | 3 × `cross-runner-chef` (helpers), 1+ × `cross-judge-chef` |
| Agent types the builder of Task B started | no `cross-runner-chef` helper; `Helpers: none` |
| Files touched by helper commits | all on Task A's file scope |
| Time of the Task's own verification | after the last `Merge branch '…-h<k>'` commit |
| Task PRs for Task A | exactly one |
| `.cross-worktrees/` after Task A merged | no `-h<k>` worktree left |

## Not shown in the demo
- How well a helper writes its part: that is judged by the Task's own verification, as for any work.
- A refused start: it can't be forced in a practice run, so it is a text Check on `handle-task.md` only.
