# Measure what a run cost: `meter`

`meter` is a terminal command that tells you what a `/cross-execute` run cost: for each agent, its tokens, dollars, minutes working and minutes waiting, and for each run of the Verification Layer, who asked for it and how many minutes it took. It reads only Claude Code's saved chat logs, so no agent spends a token on counting, and runs that ended long ago can be measured too.

- [When to use it](#when-to-use-it)
- [Set it up once](#set-it-up-once)
- [Measure a past run](#measure-a-past-run)
- [Measure a run from its own list of chats](#measure-a-run-from-its-own-list-of-chats)
- [Reading the result](#reading-the-result)
- [How each number is worked out](#how-each-number-is-worked-out)
- [If something goes wrong](#if-something-goes-wrong)

## When to use it

| You want to | Use |
|---|---|
| Find the chats that ran a plan | `meter find 6` |
| Measure a past run from those chats | `meter measure 6 --session <id>` (one `--session` per chat) |
| Measure a run whose chats are listed in `plan/plan-6/sessions.txt` | `meter measure 6` |
| Save the table somewhere other than `plan/plan-6/cost.md` | add `--out <file>` |
| Read logs from another Claude Code config folder | add `--logs <folder>/projects` |

## Set it up once

It needs Python 3 and nothing else. From the root of this repo:

```sh
echo "alias meter='$PWD/tools/meter'" >> ~/.zshrc
```

Then open a new terminal. If you use bash, write to `~/.bashrc` instead. Run it from inside the project the plan belongs to, such as Evonics_Gym, so `plan/plan-<id>/` is that project's folder.

## Measure a past run

1. Find the chats of the run:

   ```sh
   meter find 6
   ```

   It prints one line per chat that looks like plan 6's run: the session id, when the chat started, and its first message, cut to 80 characters. A chat counts when you typed `/cross-execute` with that plan's number in it, or when its Execution Agent's description or brief names the plan.

   ```text
   3289005a-ebce-4076-abdf-b0e7d19d546c  2026-12-11 13:34:56  /cross-execute plan 6
   ```

2. Measure them, with one `--session` for each chat of the run:

   ```sh
   meter measure 6 --session 3289005a-ebce-4076-abdf-b0e7d19d546c
   ```

   It writes the full table to `plan/plan-6/cost.md` and prints the short section, titled `Cost of plan 6 (measured afterwards from saved logs)`.

## Measure a run from its own list of chats

With no `--session`, `meter measure 6` reads the session ids from `plan/plan-6/sessions.txt`, one per line, and titles the section `Cost of this run`. That is the section a run pastes at the end of its final report and its Plan PR.

## Reading the result

The printed section holds:

- the total in dollars, the number of agents, and the number of test runs and their minutes;
- what each of the 3 groups cost, and its share: **verification** (judges, Check writers and reviewers, Verification Handlers, PR reviews), **building** (agents that change code) and **running the run** (the main chat, the Execution Agent, moves, git steps and everything else);
- what was spent re-loading what agents forgot after a wait;
- what the 1-hour cache cost on top of the 5-minute one, and a warning when it did not apply;
- how many times a fresh Execution Agent woke from a Handover note, and how many times it woke with no note;
- the 5 costliest kinds of agent;
- the judges by job: each `judge · <job>` with its agents, model and cost, and for a job that ran on Opus a `stayed: <reason>` read from `tools/judge-model` at the time of measuring (`no Catch Proof`, `proof stale: judge instructions changed` or the proof's own reason);
- Claude Code's own total for the same chats, and how far the meter's total is from it in %.

`cost.md` holds that section, then one line per agent and one line per test run.

Notes that can appear above the total:

| Note | Meaning |
|---|---|
| `carried on in 2 chats` | More than one chat was measured, and they are added up |
| `still running` | The agent's end is not in the logs yet. Its line counts what it used so far |
| `price unknown` | The agent ran on a model with no price in the meter, such as Haiku. Its tokens are shown, and the total leaves it out and says so |
| `built nothing` | No agent changed code. The run still gets its table |
| `<n> lines could not be read` | Some log lines were broken. The total leaves them out and says so |
| `group guessed` | The meter could not tell what the agent was for, so it is put in running the run |

## How each number is worked out

- **Agents.** The main chat, and every transcript under `<session>/subagents/`, nested ones too. The kind and description come from each transcript's `.meta.json`.
- **Tokens.** Each message is counted once, by its message id, even when the log holds it in several pieces.
- **Dollars.** Tokens times the prices in the `PRICES` table at the top of `tools/meter`, in $ per million tokens (new input / output / cache read / 5-minute cache write / 1-hour cache write): Opus 5.5 4 / 20 / 0.20 / 5 / 8, Sonnet 5.5 2 / 10 / 0.10 / 2.5 / 4. Any other model is `price unknown`.
- **Claude Code's own total.** The last `cost-state` record of each chat. The meter's total is usually a little lower, because Claude Code also counts a few calls that no transcript holds. On Evonics_Gym plan 6 the gap is 0.29%: the logs hold 136.1 million cache-read tokens on Opus where Claude Code counted 137.5 million.
- **Group.** `cross-judge-chef` and `cross-verification-chef` are verification. A `cross-execute-sub-chef` is verification when its description names a PR review, a Check, a guard or the Verification Layer, running the run when it names a move, a ship, a merge, a branch, a push or another git step, and building otherwise. A `cross-runner-chef` takes its starter's group and Task. The main chat and `cross-execute-chef` are running the run. Any other agent is running the run, marked `group guessed`.
- **Judge kind.** A `cross-judge-chef` whose description starts `judge · <job>` (`check-in`, `old-problems`, `check-review`, `coverage`, `task` or `final`) is that job. Older logs keep the labels `PR review`, `Check reviewer` and `Judge`.
- **Task.** The Task id the description names, such as `Task 6.1`, or `judge · task: 6.1`, else `—`.
- **Working and waiting.** Waiting is the time from each answer to the agent's next request: time spent on its tools, on its own agents and on idling. Working is the rest of the time from its first request to its last answer.
- **Re-loaded.** The dollars of cache writes in the first answer after a gap of more than 5 minutes, when the agent's cache has expired and its context is written again.
- **1-hour memory extra.** For every agent the run started, its 1-hour cache write tokens times the 1-hour minus the 5-minute write price of its model: on Opus 5.5, 1.2 million tokens cost $3.60 more. The main chat is left out, because it always keeps a 1-hour cache. Tokens on a model with no price add `+ price unknown`.
- **1-hour memory did not apply.** Shown when the run started an Execution Agent, a Verification Handler or an Execution Sub-agent and none of them made a 1-hour write. These three ask for the 1-hour cache in their own frontmatter (`experimental:` with `cacheTtl: 1h`). Claude Code ignores it while a subscription draws on usage credits, before version 2.1.248, and when `subagentPromptCacheTtl`, `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` or `FORCE_PROMPT_CACHING_5M` sets 5 minutes. Such a run re-loads as before. Runs from before plan 56 always show it.
- **Woke from a note.** The lines of the plan's `road map evolution` (in `plan/plan-<id>.md`) that read `- <date> · woke from the Handover note` or `- <date> · woke with no note`. A fresh Execution Agent writes one each time it starts after a long wait on you. Lines elsewhere in the plan, or that only mention these words, do not count. When the plan file is not there, the line says `Wake-ups: not counted` and why.
- **Test runs.** Each Bash command that runs the project's `record_run` runner (`-p record_run`, `python <home>/record_run.py`, a `record_run.mjs` reporter) or the first part of the `Run all` command of `<home>/coverage/layer.md`. Commands that only name the runner, such as `grep` or a script being written, do not count. Minutes run from the command to its result. A command run in the background is timed to the notice that it ended, and says `background, minutes not measured` when no such notice is in the logs. Checks is `--task <id>` when one was given, `all` when the command runs the whole layer, else the test paths it named. With no Layer File, `all` means at least the widest set of paths any run of the same chats used.

## If something goes wrong

The meter never stops a run. When it cannot measure, it prints `Cost: not measured, because <reason>`, writes the same line to the `--out` file, and exits 0. It never prints a total that leaves something out without saying so.

| You see | What to do |
|---|---|
| `the saved chat logs for this run could not be read (<path> not found)` | Check `--logs`, or that `~/.claude/projects` exists on this computer |
| `session <id> has no saved log` | The id is wrong or its log was deleted. Run `meter find <plan-id>` for the right ids |
| `no chat was given and plan/plan-<id>/sessions.txt was not found` | Give `--session`, or run it from the project's root |
| `1-hour memory did not apply (…)` | Check `claude --version` is 2.1.248 or later, that no setting or environment variable sets the subagent cache to 5 minutes, and whether the run drew on usage credits |
| `Wake-ups: not counted, because plan/plan-<id>.md was not found` | Run it from the root of the project the plan belongs to, or of the Plan Branch's worktree |
| `Claude Code's own total: not recorded` | Claude Code writes its total when a chat ends, so a chat still open or cut off has none. The meter's own total is still shown |

The meter writes nothing but the `--out` file and the terminal. It never changes the logs.
