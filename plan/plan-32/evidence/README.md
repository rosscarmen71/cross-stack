# Plan 32: the three practice runs

**How they were run.** The plan asks for runs with a scripted user, in a test home that installed the stack from the README. The test home was built that way (`python3 -m test.plan_32.practice_run home`), but it cannot sign in to Claude Code: `claude -p` there answers "Not logged in · Please run /login", and only you can sign in. So each run was a fresh sub-agent of the building chat, on Opus, told to follow only the skills and agent definitions installed in the test home, on its own throwaway git project under the scratchpad. The scripted user's answers were fixed in each brief, and every question had to be written to `questions.md` before its answer was taken. The sub-agents could not start agents of their own, so `/cross-verification`'s judge (steps 6.3 and 6.4) did not run inside the runs. In run 3, the one agent played the Execution Agent and the Verification Handler and Execution Sub-agent it would have started.

| Folder | Run | What it shows |
|---|---|---|
| `run-1/` | A new project, Shelf: plan 1 from scratch, then plan 1 built, a test added by hand, and plan 2 (reuse, change, remove, a run-only guard) | Paths 1 to 4 and 7, Must-haves 1 and 4 |
| `run-2/` | An old per-plan project, Ledger, gets plan 2 | Must-have 3 |
| `run-2b/` | Ledger with a blank Layer File beside its per-plan map | The half-moved stop |
| `run-3/` | Shelf later: plan 4 finishes with a run-only guard, then plan 3 (Task 3.1 in main) is dropped and kept; a `cross-mode · <date>` Check sits in the layer | Paths 8 to 10, Must-haves 1 and 4 |

Each run folder holds `git-log.txt`, `changed-files.txt` (each branch against main), `checker.txt` (`check-coverage-maps` on each branch), `layer-<branch>/` (the Coverage Maps), `questions.md` when anything was asked, and trimmed transcripts. `verdict-sonnet.md` and `verdict-haiku.md` are the two judges' scores against demo 01. `must-have-6.txt` is the check that your real setup was untouched.

Paths 5 (Missed Impact), 6 (repaired), 11 (take out) and 12 (paused) were not reached by any run. Their rules are checked in the skill text by `test/plan_32/`.
