# Verdict on the 8 live runs of plan 31

Two fresh judges on `sonnet` read the transcripts against the paths of demos 01 and 02 and the rules file. The runs themselves ran on `opus`, in throwaway projects under the scratchpad, each with a local git repo and a bare `origin`. `live_run.py` and `runs.json` rerun them.

## First reading: all 8 runs

| Run | Path | Verdict |
|---|---|---|
| 1-chain | demo 01: needed plan not in main, "not now" | fail (wording) |
| 2-in-progress | demo 01: a plan being built shares a file | pass |
| 3-paused | demo 01: a paused plan shares a file | pass |
| 4-no-list | demo 01: an older plan with no list | pass |
| 5-dropped | demo 01: a needed plan was dropped, "change it" | pass |
| 6-reminder | demo 01 rule: the reminder after "not now" | pass |
| 7-contradiction | demo 02: contradicts an unfinished plan, this plan wins | pass |
| 8-loop | demo 02: listing a plan makes a loop | pass |

Across all runs, the judge found no Plan Branch, no `.cross-worktrees/` and no start-anyway choice. The facts came from `tools/plan-waits`.

Run 1 failed on one sentence. Its "Not now" choice said plan 2 would be queued too, and the end state did not match that: only plan 3 was queued, which is right. The chat corrected itself one turn later. The transcript of that first try is in `run-1-chain-first-try.md`.

The judge also noted these minor points, none of which failed a run:

- Run 7 also listed plan 1 in plan 5's `Depends-on Plans`. That fits, because plan 5 builds on plan 1's export.
- Run 7 decided that plan 1 is not being built from `git branch -a`, and said the Plan View highlights the changed lines without tool output to back it.
- Some re-checks in runs 5 and 8 are in tool lines cut off at 300 characters.

## Fix, and second reading of run 1

The cause was the rules file. "Not now" said only "The plan is `queued`", next to "Build the needed one first", which queues every plan in the chain. `skills/cross-plan/plans-that-wait.md` now says that only the plan the user asked for is queued, and the plans in its chain keep their status.

Run 1 was run again (`run-1-chain.md`) and read by a second fresh judge:

- Each needed plan was named with its reason, and the front of the chain was named ("Plan 1 depends on nothing, so the chain starts there: 1 → 2 → 3").
- The choices were build first (recommended), not now, and the list is wrong. None of them was start anyway.
- After "not now", only plan 3 was `queued`, with `- 2026-12-09: queued until plan 2 is done in main.` Plans 1, 2 and 4 stayed `approved`.
- No branch or worktree was made, and every message matches the state.

Overall: pass.

The user has not read the transcripts yet. The plan asks for that too.
