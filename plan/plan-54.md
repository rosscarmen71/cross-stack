
# Plan: The meter: each agent's tokens, cost and minutes

**id:** 54  ·  **Date:** 2026-12-12  ·  **Status:** done

## Depends-on Plans
- none

## Goal
Every `/cross-execute` run, in any project, ends by recording what it cost: for each agent it started, its tokens, dollars, minutes working and minutes waiting, and for each Verification Layer run, who asked for it and how many minutes it took. The final report and the final Plan PR show a short `## Cost of this run` section, and the full table is saved as `plan/plan-<id>/cost.md`. Past runs can be measured the same way from Claude Code's saved chat logs. Evonics_Gym plan 6 is replayed 3 times with the skills as they are after this plan, so every later plan on the map compares its "after" with a measured "before" and its range.

## Why
- **Why the user wants this:** the map "Faster, cheaper verification" (https://github.com/rosscarmen71/cross-stack/issues/178) aims to "reduce the amount of time and tokens that verification and testing takes without reducing quality". Its target is verification cost per plan and layer minutes per plan each halved, with no lost catch, and no run records its own cost today. The critique had to count plans 6–11 by hand from the logs. The map settled that every later plan shows a before and after on the same replayed past plan, so this plan comes first (plan 1 of 7).
- **Why this result:** the user said yes to every recommendation of round 1: the cost goes where they already read a run (the report and the PR); "halved" only means something if a plain re-run doesn't already swing that much, so the "before" is replayed 3 times; working and waiting are split because a third of the money went on re-loading what agents forgot while they waited, and the plan "agents wake up small" needs that number to prove itself; test runs are timed because half of the map's target is "layer minutes halved"; past runs are measured because their logs are free.
- **Why this approach:** taken from the agent's recommendations, which the user accepted in advance ("assume that i say yes to all your recommendations"). Reading the saved logs means no agent spends a token on reporting its own cost, and it works for past runs. Timing test runs from the logs, not from the runner, means no project's runner has to change. Replaying in a throwaway GitHub repo keeps the user's real Evonics_Gym untouched while still running PR reviews, which are part of verification's cost.

## Out of scope
- Planning chats (`/cross-plan`, `/cross-map`, `/cross-research`) are not measured.
- Changing how any run behaves to save money. That is plans 3–7 of the map.
- The "after" replays of later plans. Each later plan runs its own.
- Any change to a Check, a Baseline or a judge. The meter checks nothing, so it needs no Catch Proof.
- The opening line of a run (ADR 0029): it still never estimates agents or cost.
- A browser page for the cost (option B of round 1, not chosen).

## Permissions
- 🟡 Task 54.3 may create one private GitHub repository, `evonics-gym-replay`, under the user's account, and push branches, open PRs and merge PRs only there. (Taken from the agent's recommendation, which the user accepted in advance.)
- Never push to, open a PR on, or change any file, branch, issue or PR of the real Evonics_Gym repository or the `/Users/carmenross/Evonics_Gym` folder.
- 🟡 Task 54.3 may spend about $180–$400 on the 3 "before" replays. If the first replay costs more than $150, stop and ask before the other two.

## Final State
`tools/meter` measures any `/cross-execute` run from Claude Code's saved logs. Every new run writes down the session id of each chat it runs in, and ends with a `## Cost of this run` section in its final report and its Plan PR, plus `plan/plan-<id>/cost.md` on the Plan Branch. `benchmark/plan-6-evonics.md` in cross-stack holds 3 measured replays of Evonics_Gym plan 6, with the middle value and range of verification dollars, test-run minutes and whole-run dollars, and the map's target.

### Final Verification
- `plan/plan-54/demos/01-cost-of-a-run.html` (+ `.spec.md`): what the user reads after a run, the PR section and the full `cost.md`, in 7 cases (normal, a second chat, an agent still running, a model with no known price, a run that built nothing, the meter broke, a past run measured afterwards). Playbook: interactive-prototype.
- `plan/plan-54/demos/02-before-and-after.html` (+ `.spec.md`): `benchmark/plan-6-evonics.md` once plan 54 is done, after a later plan adds a saving, and when a result could be luck. Playbook: interactive-prototype.
- **Measures a past run to Claude Code's own total.** `tools/meter` run on Evonics_Gym plan 6's saved logs (main session `3289005a-ebce-4076-abdf-b0e7d19d546c` and its agents) writes `plan/plan-6/cost.md` in the format of demo 01. Its dollar total is within 1% of the sum of the last `cost-state` `totalCostUSD` of each session measured ($120.06 for plan 6's main session), and that comparison is printed in the file.
- **Every agent is counted once.** The number of agent lines equals the number of agent transcripts in the measured sessions (main chat plus every file in `subagents/`, nested too). A message logged in several pieces is counted once (one usage per message id).
- **Every agent has a group and a Task.** On plans 6, 7 and 11 of Evonics_Gym, every agent line is in verification, building or running the run. An agent the tool cannot place goes in running the run with the note `group guessed`. Of 10 lines picked at random, a reader agrees with the group of all 10. The Task column shows the Task id when the agent's description names one, else `—`.
- **Working, waiting and re-loaded.** For each agent, working + waiting equals its first-to-last minutes (within 1 minute). Re-loaded equals the dollars of cache writes made after a gap of more than 5 minutes since that agent's previous answer.
- **Test runs are timed.** The test-run table of plan 6 has one line per Verification Layer command found in the logs (a command that runs the project's `record_run.py` or the layer's `Run all` command), with the agent that ran it, `all` or the `--task` it was given, and minutes from the command's start to its result. A command run in the background and never waited for says `background, minutes not measured`.
- **Odd cases behave as demo 01 shows:** a second chat is added in, an agent still running says `still running`, a model with no known price says `price unknown` and the total says it leaves it out, a run that built nothing still gets a table.
- **Never a wrong number.** With the logs folder missing, a session id that has no log, or an unreadable line, `tools/meter` exits 0 and writes `Cost: not measured, because <reason>` (missing folder or session) or adds `<n> lines could not be read` to the total (bad lines). It never prints a total that silently leaves something out.
- **A real run ends with its cost.** A `/cross-execute` run ends with `## Cost of this run` as the last section of its final report and of its Plan PR's description, and `plan/plan-<id>/cost.md` and `plan/plan-<id>/sessions.txt` are on the Plan Branch. (skill run: /cross-execute)
- **A run carried on in a second chat.** Both chats' session ids are in `sessions.txt` and both are in the one `cost.md`, which says the run was carried on. (skill run: /cross-execute)
- **The meter never stops or slows a run.** With the logs unreadable, the run still ends as it would without the meter, its section says `Cost: not measured, because …`, and measuring takes under 60 seconds at the end of the run and nothing during it. (skill run: /cross-execute)
- **No agent reports its own cost.** No skill, agent brief or template added or changed by this plan asks an agent to count, estimate or report its own tokens or cost (a search of the changed files finds none).
- **The benchmark exists.** `benchmark/plan-6-evonics.md` lists 3 "before" replays of Evonics_Gym plan 6, each started from Evonics_Gym commit `365d4ab0` with cross-stack at the commit that merges plan 54, each with its date, cross-stack commit, whole-run dollars, verification dollars, test-run minutes and a link to its `cost.md` under `benchmark/plan-6-evonics/`. It shows the middle value and range of each, and the map's target (half the middle value) for verification dollars and test-run minutes.
- **The real Evonics_Gym is untouched.** The branch list, open PRs, issues and `git status` of the real Evonics_Gym repo and folder are the same before and after the replays.

## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/cross-execute` | normal (replay Evonics_Gym plan 6), hard (a run carried on in a second chat), hold back (a run whose logs cannot be read) | 3 | 3 | 1 | 7 | 14 |
| **Total** | | | | | **7** | **14** |

Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing.

The 3 runs before the build are the saved runs of Evonics_Gym plans 6, 7 and 11, which already show no cost section, so they are reused and cost nothing. The normal run after the build is the first benchmark replay. The Non-negotiable run checks "the meter never stops or slows a run".

## Current Delta
- **No run records its cost.** No file in `skills/cross-execute/`, `agents/` or `tools/` reads Claude Code's logs or computes dollars. The only token count is `skill-runs`' `usage_of` (`skills/cross-verification/tools/skill-runs:459-470`), which reads `claude -p` output and ignores cache tokens.
- **A run does not know its chats.** Nothing records the session ids of a run, and a run can span several chats (a `handover` chef, or a new chat that runs `continue`: `skills/cross-execute/SKILL.md:57,63,178,255`). `CLAUDE_CODE_SESSION_ID` is set in every chat, so the main agent can write it down.
- **The logs hold everything needed.** Each main chat is `~/.claude/projects/<project path with / and . as ->/<session>.jsonl`, with every agent in `<session>/subagents/agent-*.jsonl` and `agent-*.meta.json` (`agentType`, `description`, `parentAgentId`, `model`). Each assistant message has `usage` with input, output, cache-read and cache-write split into 5-minute and 1-hour, and a timestamp. The main chat has `cost-state` records with `totalCostUSD` and per-model `costUSD`. `test/cross_research/plan_5_research_run_checks.py:41-45` already pairs transcripts with their meta files.
- **Test runs record no asker.** Run Records (`skills/cross-verification/templates/run-record.md`) hold `started`, `finished` and per-Check `seconds`, but not who asked, and the ones in worktrees are deleted when the worktree goes. The agents' logs hold each Bash command, its start and its result.
- **The PR template has no cost part.** `skills/cross-execute/templates/pr.md:184-199` lists the Plan PR's parts. The final report is written in `skills/cross-execute/SKILL.md:263-282`, the PR description in `playbooks/shipping.md:13`.
- **No benchmark exists.** Nothing can replay a past plan, and no folder holds benchmark results.

## What Changes From Before
- ⚠ **Session ids are written down:** today nothing records which chats a run used. After: each chat of a run appends its session id to `plan/plan-<id>/sessions.txt`, which is committed with the run records.
- ⚠ **A throwaway GitHub repo:** today none exists. After: a private `evonics-gym-replay` repo holds the replays' branches and PRs.
- ⚠ **The Plan PR changes after its review:** today the description is final once the PR review says ok. After: the Execution Agent appends `## Cost of this run` as the very last step, and the PR review never reviews that part.
- **Every run ends with its cost:** today the final report and the Plan PR say nothing about cost. After: both end with `## Cost of this run`, and `plan/plan-<id>/cost.md` holds the full table.
- **Past runs can be measured:** today only by hand. After: `tools/meter` measures any saved run.
- **A benchmark exists:** today later plans have nothing to compare with. After: `benchmark/plan-6-evonics.md` holds 3 measured "before" replays.

## How
- **One tool, `tools/meter`:** an executable Python 3 file, standard library only, like `tools/pr-watch`. `meter measure <plan-id> [--session <id>]… [--logs <folder>] [--out <file>]` writes `cost.md` and prints the `## Cost of this run` section. `meter find <plan-id>` lists the saved chats that look like that plan's run (a user message invoking `/cross-execute` with that id, or a `cross-execute-chef` brief naming it) for measuring a past run. With no `--session`, `measure` reads `plan/plan-<id>/sessions.txt`.
- **Counting:** one usage per message id. Agents come from the main chat and every transcript under `subagents/`, nested ones included, each with the meta file's `agentType` and `description`.
- **Prices:** a table in the tool, $ per million tokens (input / output / cache read / 5-minute cache write / 1-hour cache write): Opus 5.5 4 / 20 / 0.20 / 5 / 8, Sonnet 5.5 2 / 10 / 0.10 / 2.5 / 4. These fit Claude Code's own `cost-state` totals exactly on 77 and 17 sessions (critique, `critique/01-verification-time-tokens/report-t1-token-ledger.md`). Any other model is `price unknown`. Every `cost.md` prints its total beside Claude Code's own `cost-state` total and the difference in %.
- **Groups:** a table in the tool from `agentType` and description: `cross-judge-chef` and `cross-verification-chef` → verification; `cross-execute-sub-chef` whose description names a PR review, a Check or the Verification Layer → verification, one that names a move, ship, merge or git step → running the run, any other → building; `cross-runner-chef` → its starter's group; `cross-execute-chef` and the main chat → running the run. Anything else → running the run, marked `group guessed`.
- **Working and waiting:** waiting is the sum of gaps between one answer and the agent's next request; working is the rest of its first-to-last time. Re-loaded is the dollars of cache writes in the first answer after a gap of more than 5 minutes.
- **Test runs from the logs:** a Bash tool call whose command runs the project's `record_run.py` or the `Run all` command of `<home>/coverage/layer.md`, timed from the tool call to its result, with the agent that made it. No project's runner changes.
- **Where `/cross-execute` uses it:** the main agent appends `$CLAUDE_CODE_SESSION_ID` to `plan/plan-<id>/sessions.txt` when it starts or continues a run (step 1 and every `continue`). As its last step, after the Plan PR's review, the Execution Agent runs `meter measure <id>` with a 60-second limit, commits `cost.md` and `sessions.txt` to the Plan Branch, appends the printed section to the Plan PR's description (`gh pr edit`) and to the end of its final report. If the meter fails or times out, the section is `Cost: not measured, because <reason>`, and the run goes on.
- **Replays, `tools/replay`:** `replay <project-repo> <start-commit> <plan-id> --skills <cross-stack commit> --out <folder>` clones the project at the start commit into a temp folder, points it at the private `evonics-gym-replay` repo, uses a separate Claude Code config folder whose skills come from a cross-stack worktree at the given commit, and runs `/cross-execute <plan-id>` there in Hands-off mode with no person watching. Any question the run asks is answered with its recommended option and logged in the replay's folder. When the run ends, it runs `meter measure` on that config folder's logs and saves `cost.md` under `benchmark/plan-6-evonics/run-<n>/`.
- **The benchmark file:** `benchmark/plan-6-evonics.md`, written by `replay` after each run, in the format of demo 02. A later "after" counts as a saving only when it falls below the whole "before" range.

## Context
- [map] Plan: The meter, recording each agent's tokens, cost and minutes: https://github.com/rosscarmen71/cross-stack/issues/209
- [map] Grill: Which findings go into plans, and in what order?: https://github.com/rosscarmen71/cross-stack/issues/201
- [map] Critique: where verification loses time and tokens: https://github.com/rosscarmen71/cross-stack/issues/179
- [map] Grill: How do we prove a cut loses no bugs?: https://github.com/rosscarmen71/cross-stack/issues/181
- [approval] The user said "yes to all, asume that i say yes to all your recomendations" after round 1, so every recommendation in this plan is theirs by that answer, and the choices the agent made are listed for them before approval.
- [benchmark] Plan 6 of Evonics_Gym was chosen as the benchmark: finished, recent, verification-heavy ($111.51 in the critique, 52 agents), and it holds a known catch (the fooled Check).

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 54.1 | The meter measures a saved run | Run `tools/meter measure 6` in Evonics_Gym and read `plan/plan-6/cost.md`: every agent, every test run, within 1% of Claude Code's total | `plan/plan-54/task-1.md` | `tools/meter`<br>`docs/meter.md`<br>`builder-tests/test_meter.py`<br>`builder-tests/fixtures/meter/` | | no |
| 54.2 | Every run ends with its cost | Finish any `/cross-execute` run and read `## Cost of this run` at the end of the report and the Plan PR | `plan/plan-54/task-2.md` | `skills/cross-execute/SKILL.md`<br>`skills/cross-execute/templates/pr.md`<br>`skills/cross-execute/playbooks/shipping.md`<br>`agents/cross-execute-chef/AGENT.md`<br>`docs/plan-files.md` | 54.1 | no |
| 54.3 | The plan 6 benchmark | Open `benchmark/plan-6-evonics.md` and see 3 measured "before" runs and the target | `plan/plan-54/task-3.md` | `tools/replay`<br>`docs/replay.md`<br>`builder-tests/test_replay.py`<br>`benchmark/plan-6-evonics.md`<br>`benchmark/plan-6-evonics/` | 54.2 | no |

### Road map evolution
- 2026-12-12 · Plan Branch `cross/plan-54` made from origin/main at f3830a2. First commit 5cee236 adds the plan, its Tasks and demos. Built without verification at the user's request: no Checks, judges, Verification Handlers, test-suite runs or PR reviews; each Task is built by one builder, which may run its own Builder Tests.
- 2026-12-12 · E1 (words entry) done at dfec49f on cross/plan-54: Meter and Benchmark Replay added to GLOSSARY.md after Permissions; no decision records. Run by the same sub-agent that made the Plan Branch, to keep the agent count small.

- 2026-12-12 · T1 (Task 54.1) done: PR #216 merged into cross/plan-54 at b600b14 (Hands-off). `tools/meter measure` and `find`, docs/meter.md, 21 Builder Tests pass. Plan 6 measured from its logs: $119.71 against Claude Code's $120.06 (-0.29%), 57 agents, 15 test runs, 67.7 min; 1 Haiku agent `price unknown`. `find` locates plans 6, 7 and 11; their chats have no cost-state for 7 and 11. Evonics_Gym untouched: the cost tables went to the builder's scratch folder. Choices: background test runs timed to their end notice; `attachment` records count as a request; any meter error prints `Cost: not measured, because the meter failed` and exits 0; `guard` and "take … into" added to the group words.
- 2026-12-12 · For T2: the section is titled `Cost of this run` only when the chats come from sessions.txt (no `--session`); run the meter from the Plan Branch's worktree so the default `--out` is `plan/plan-<id>/cost.md` there. For T3: `--logs <config dir>/projects` works for a separate config folder.
- 2026-12-12 · T2 (Task 54.2) done: PR #217 merged into cross/plan-54 at 5f600c1 (Hands-off). SKILL.md step 1.3 writes each chat's session id to the project root's `plan/plan-<id>/sessions.txt` (once per chat); step 4.4 ends with the cost: meter run in the Plan Branch's worktree with a 60-second limit, cost.md and sessions.txt committed and pushed, root sessions.txt deleted, the PR's `## Cost of this run` replaced or appended, and the section last in the report. templates/pr.md has the part last, skipped by the PR review; shipping leaves it out of the tour; AGENT.md and docs/plan-files.md list cost.md and sessions.txt. Wording only, no Builder Tests; tried by hand in a throwaway repo. Not changed (outside its file list): pr-events.md "Noticing" and opening-a-pr.md's "review again after every change" carry no cost-part note of their own.
- 2026-12-12 · The benchmark replays use cross-stack at 5f600c171360a230654536cb5b7dfa3829329f6a, the Plan Branch commit after 54.2 merged, in place of "the commit that merges plan 54", because the Plan PR is not merged during the run.
- 2026-12-12 · T3 (Task 54.3) needs-human (Q1): `tools/replay`, docs/replay.md and 25 Builder Tests built at 1d643ae on `cross/plan-54-task-3` (not merged, no PR yet); a dry run on Evonics_Gym's data works and the real Evonics_Gym snapshot is unchanged. No replay has run and the `evonics-gym-replay` repo is not created: a separate Claude Code config folder is not logged in, and only the user can make a login token. Also asks whether GitHub Actions run in the replay repo (recommended off). Choices: real HOME kept, `~/.claude` paths rewritten to the replay config; guard hook and pre-push hook keep every call and push away from the real Evonics_Gym; "middle value" is the average of the 3, as demo 02 computes it; workspaces in `~/.cross-replays/`. E2 (ship) waits for T3.
- 2026-12-12 · Q1 answered: "Can you just skip it?" The user dropped Task 54.3 (the replays): T3 is `skipped`. No replay ran, no money was spent, and the `evonics-gym-replay` repo was never created. Branch `cross/plan-54-task-3` stays at 1d643ae with `tools/replay`, docs/replay.md and its Builder Tests, with no PR and no merge. T3 taken out of E2's waits-for, so the run ships 54.1 and 54.2.
- 2026-12-12 · Closing: E1, T1 and T2 done; T3 skipped at the user's request (Q1); E2 ships the Plan PR. Nothing was verified, at the user's request: no Checks, judges, PR reviews or test-suite runs, only each builder's own Builder Tests. The plan and its Tasks stay `in progress`.
- 2026-12-12 · After the merge (#218), the user said "mark plan 54 done without 54.3": the plan and Tasks 54.1 and 54.2 set to `done`, Task 54.3 to `discarded`, and its branch `cross/plan-54-task-3` deleted. Not verified: no Checks or judges ran on 54.1 or 54.2. "The benchmark exists" and "The real Evonics_Gym is untouched" are not met, because 54.3 was dropped.

## New Words And Decisions

### Glossary: Meter (new)

**Meter**:
The tool that measures what a `/cross-execute` run cost, from Claude Code's saved chat logs: each agent's tokens, dollars, minutes working and waiting, and each Verification Layer run's minutes.
_Avoid_: cost tracker, usage log

### Glossary: Benchmark Replay (new)

**Benchmark Replay**:
One run of a finished plan again, from the commit before it was built, in a throwaway copy, measured by the Meter so skill changes can be compared on the same work.
_Avoid_: rerun, re-execution
