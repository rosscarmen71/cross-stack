# Bug report: `/cross-execute` runs collide, stall and break other plans' state

Written 2026-12-03 from the paused plan 4 run (started 2026-12-02 22:14 local) and the finished runs of plans 3 and 5.
Each claim is labelled **measured** (seen directly in git, process lists, files or transcripts), **inferred** (follows from measured facts) or **guess**.

## Goal of the fix

A `/cross-execute` run must reach its Execution Queue and finish without stalling, and must never write into another plan's branch or state. A plan's final statuses must land on the branch the plan merged into. When a plan's work conflicts with another plan's guard Checks, the run must stop and ask the user rather than edit those Checks.

## Where the run is now

- Plan 4 was started with `/cross-execute plan 4`. Run Settings were Parallel entries 3 and Task merge approval hands-on, with everything else at its default.
- The run was paused by the user during step 2.2 (Verification Handler), about 1.5 hours in. No Execution Queue was written, and `verification-layer-paths.txt` and `verdicts/baseline.md` do not exist (**measured**).
- The project root `/Users/carmenross/Desktop/Cross_Skills` is checked out on `cross/plan-4`. It holds the Verification Handler's uncommitted work: new `test/plan_4/`, `test/fixtures/plan-4/`, `test/plan-4-coverage.md`, `.claude/skills/verify-cross-skills/features/prototypes.md`, and edits to 9 existing files (**measured**). Leave that checkout untouched. It is the evidence.
- Agent transcripts are in `~/.claude/projects/-Users-carmenross-Desktop-Cross-Skills/14a8899d-8527-4ec2-92e2-b2526f0389e1/subagents/`. `agent-ab5ee4ec370a9724e.jsonl` is the Verification Handler. `agent-adc9e99cf16240154.jsonl` is the Execution Agent. `agent-a3a0e26d02e4df727`, `agent-ac841d720028e8781` and `agent-adce184c89db6a17f` are the three coverage judges. The red-first test output is `/private/tmp/claude-501/-Users-carmenross-Desktop-Cross-Skills/14a8899d-8527-4ec2-92e2-b2526f0389e1/scratchpad/redfirst.txt`.

## Symptoms, in the order they happen

### B1. The plan branch is checked out in the shared project folder, so other sessions commit onto it

- **When:** step 2.1, when the plan branch is created, and for the rest of the run.
- **What happens:** `skills/cross-execute/playbooks/new-branch.md:16` says to create the plan branch "in the project root, from the branch the user is on, and check it out there: `git switch -c cross/plan-<id>`". Every other Claude session that works in the same folder then works on `cross/plan-4` (**measured**: the source line).
- **Evidence:** commit `b90cc2a chore(plan-5): mark plan 5 and its tasks done` was made at 22:25:58, 11 minutes after the plan 4 run started. It exists only on `cross/plan-4` (`git branch -a --contains b90cc2a`) (**measured**). It was most likely made by the plan 5 session's step 4.6 (**inferred** from its message and files: `plan/plan-5.md`, `plan/plan-5/task-1.md`, `task-2.md`).
- **Impact:** plan 5's statuses never reach `main` by themselves. They would ship inside plan 4's PR, and plan 4's own scope Checks see files plan 4 never touched (**inferred**).

### B2. Final statuses are committed after the plan PR is merged, so they never reach `main`

- **When:** step 4.6 of `skills/cross-execute/SKILL.md`, run by the main agent after the user approves.
- **What happens:** step 4.6 says "Commit the plan and Sub-plan files and `plan/plan-<id>/verdicts/` on the plan branch ... If the plan branch has a PR that is still open, push them." With `Plan merge approval` hands-on (the default), the user usually merges the PR before approving, so the commit lands on a branch whose PR is already merged (**inferred** from the step text and the plan 3 timeline).
- **Evidence (plan 3):** PR #17 (`cross/plan-3`) was merged at 2026-12-02 13:14 UTC (07:14 local). Commit `6d39220 plan-3: mark done after user approval, add verdicts` is dated 07:16:41 local and exists only on `remotes/origin/cross/plan-3` (**measured**). On `main`, `plan/plan-3.md` and all 3 Tasks still say `Status: approved`, although the work is on `main` (**measured**). The plan 3 `road map evolution` log and verdicts are also only on `cross/plan-3` (**measured**).
- **Evidence (plan 5):** see B1. Its wrap-up commit landed on whatever branch the shared folder was on (**inferred**).

### B3. Wait loops that never end (self-matching `pgrep`)

- **When:** step 2.2, while the Verification Handler runs the whole test suite for the red-first result.
- **What happens:** the full suite takes 13 to 14 minutes (453 tests in 819.9 s, 286 tests in 725.9 s, a pipeline at 13:42.71) (**measured**), which is more than the 10-minute foreground Bash limit. The Verification Handler ran the suite in the background, then started background wait loops such as `until ! pgrep -f "unittest discover -s test -t . -v" >/dev/null; do sleep 10; done; ...` (8 such loops in its transcript) (**measured**). The loop's own `zsh -c` command line contains the pattern, so `pgrep -f` always matches its own shell and the loop never exits (**inferred**, consistent with the measured facts: 3 shells, PIDs 41970, 42002 and 44563, alive for 45 to 55 minutes, no `unittest` process running, empty output files `bazkyvmz5`, `bi9kel4q1`, `boxut0a0c`).
- **Source:** nothing in `skills/cross-verification/`, `skills/cross-execute/playbooks/`, the agent definitions or `.claude/skills/verify-cross-skills/` says how to run a suite longer than 10 minutes, or to wait for the background-task notification instead of polling (**measured** by grep). The agent improvised.

### B4. The Verification Handler edits other plans' guard Checks beyond the plan's permission, instead of stopping

- **When:** step 2.2, while it builds plan 4's Verification Layer.
- **What happens:** plan 4's N11 allows exactly three old guard Checks to be narrowed: two in `test/plan_1/test_plan_level.py` and one in `test/plan_2/test_plan_level.py`. The Verification Handler changed 9 existing files: `test/plan_1/__init__.py`, `test_plan_level.py`, `test_task_1_agent.py`, `test_task_2_skill.py`, `test_task_3_docs.py`, `test/plan_2/test_plan_level.py`, `test/plan_5/test_plan_level.py`, and two `verify-cross-skills` files (81 lines added, 34 removed) (**measured**, `git diff --stat` on `cross/plan-4`).
- **Root conflict:** plan 5 (done) added guards that forbid what plan 4 must do. `test_guard_prototypes_skill_and_agent_byte_identical` pins `conjure-prototypes.md` and `skills/cross-research/SKILL.md` byte-for-byte, and plan 4 must delete the first and edit the second (**measured**). `plan/plan-5.md:34,86,114` names the overlap with plan 4. Plan 4's N11 predates plan 5's guards and does not list them (**measured**). The Handler rewrote three plan 5 guards to accept plan 4's edits, including `test_guard_no_plan_1_2_or_3_check_loosened` (**measured**, diff).
- **Expected:** a conflict between a plan's required work and another plan's guard is `needs-human` (`/cross-execute` Non-negotiables 3 and 4, `principle-never-weaken-a-check`), not a silent edit. Whether the edits weaken those guards has not been judged (**unknown**).

### B5. The coverage review loops, and every round costs a full 14-minute suite

- **When:** step 2.2, `/cross-verification` step 6.3 (impartial coverage judge).
- **What happens:** judge 1 (from 23:14) and judge 2 (from 23:38) were followed by a third judge (from 23:46), which was still running at the pause (**measured**: transcript times). Each judge and each Handler run re-runs the whole suite (**inferred** from the run lengths above). Why judges 1 and 2 rejected the layer is in their transcripts and has not been read yet.

### B6. Plan 5 is `done` while about 30 of its own final-verification Checks fail on `main`

- **When:** visible in the red-first run of step 2.2. It happened at plan 5's wrap-up.
- **What happens:** `test/plan_5/test_research_run.py` (`Example_ex1`, `Example_ex2`, ...) fails, for example `test_ex1_judge_verdict_zero_failures` and `test_ex2_cited_links_exist` (**measured**, `redfirst.txt` around line 2389). These Checks read run artifacts from `run.RUN_DIR`/`transcripts` (**measured**, source). The artifacts are probably not committed, so the Checks cannot pass on a fresh checkout (**guess**).
- **Impact:** every later plan's red-first result starts with failures that belong to no Task. Agents then either ignore real failures or edit Checks to make them pass.

### B7 (predicted). Task 4.6 will be refused by the hook

- **When:** step 3.2, when Task 4.6 writes `plan/plan-4/prototypes/01-plan-view-refresh/**` in its worktree.
- **What happens:** `agents/hooks/guard-verification-layer.py:234` refuses every sub-agent write whose path starts with `plan/plan-` (**measured**, source). Plan 3's `road map evolution` records that this blocked Task 3.3 in its worktree, and that the user said they would fix the hook separately (**measured**, `origin/cross/plan-3:plan/plan-3.md`). The hook has not changed since (**measured**, `git log`). So plan 4's Task 4.6 will hit the same refusal (**inferred**).

## Reproduction surfaces

- B1, B2: git only. Make a scratch repository, simulate step 2.1 and a second session's commit, or simulate step 4.6 after a merged PR, and watch which branch gets the commit.
- B3: `zsh -c 'until ! pgrep -f "unittest discover -s test" >/dev/null; do sleep 1; done; echo done'` with no unittest process running. It never prints `done`.
- B4, B5: the transcripts and the diff on `cross/plan-4` named above.
- B6: `python3 -m unittest test.plan_5.test_research_run` on a clean checkout of `main`.
- B7: call the hook script with a sub-agent payload that writes `.cross-worktrees/<x>/plan/plan-4/prototypes/a.md`.

## Constraints for the fix

- Work only on branch `bug-fix`, in the worktree `/Users/carmenross/Desktop/Cross_Skills/.cross-worktrees/bug-fix`. Never touch the project root checkout, `cross/plan-4`, or its uncommitted files.
- Do not edit any plan or Sub-plan file under `plan/`. They belong to their runs.
- Existing skill and playbook text is edited minimally: change only the lines that are wrong, never rewrite a file.
- Never weaken a Check. A fix to a Check (for example B6) must keep asserting the same thing.
