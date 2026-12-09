# Spec: Helpers and honest checking, one build before and after

## Behaviors
- **Given** a plan of 3 Tasks where 7.2 depends on 7.1 and 7.3 depends on nothing, with `Parallel entries` 2, **when** the user confirms the plan in `/cross-execute` step 1, **then** the main agent's next message holds the line `Building plan 7: 3 Tasks, up to 2 at a time. Each Task gets its own builder and a fresh checker.` before the Execution Agent is started.
- **Given** a Task whose Sub-plan fixes the shared choices and names three parts that share no files, **when** its builder reaches step 3 of `handle-task.md`, **then** it commits the shared choices, starts one `cross-runner-chef` helper per part, each in its own worktree, and after every helper returns, reads each helper's diff, merges it, and only then asks one fresh judge for a verification.
- **Given** a Task of one small part, **when** its builder reaches step 3, **then** it starts no helper.
- **Given** a helper of a builder, **when** it reads, searches, edits or runs a Check, or edits a file outside its Task's file list, **then** the hook refuses the call.
- **Given** a builder whose conversation Claude Code has compacted, **when** its next verification point passes, **then** it stops and reports `handover`, and the Execution Agent starts a fresh builder that continues in the same worktree and branch from the first Actionable Item not done.
- **Given** a Task's own verification where every Check passes, the Builder Tests are honest and no Check was fooled, **when** the judge finds a cheat and proves it by running something, **then** the verdict is `problem` with a failure of kind `cheat`.
- **Given** the same, **when** the judge shows, by running something, the work failing at what the Sub-plan says it is for, in a case no Check covers, **then** the verdict is `problem` with a failure of kind `fails at its job`.
- **Given** the same, **when** the judge suspects a cheat but no run proves it, **then** the verdict passes, its `Suspicions` line holds one plain-words line for it, and the Task PR's `## Bad news` holds that line after `Not proven: `.
- **Given** a Task PR description that leaves out a line of its last verdict's `Suspicions`, **when** the PR review reads it, **then** it replies `send back`, naming the missing line.

## Rules

### What a build says at its start
1. **The opening line.** In `/cross-execute` step 1.4, before it starts the Execution Agent, the main agent writes exactly one line: `Building plan <id>: <n> Task(s), up to <k> at a time. Each Task gets its own builder and a fresh checker.` `<n>` is the number of Tasks in the run, including the Tasks added because a chosen Task depends on them. `<k>` is the smaller of `Parallel entries` and the largest number of Tasks in the run none of which depends on another, directly or through others. With one Task, it says `1 Task, up to 1 at a time`.
2. **Only what is certain.** The line never gives a total number of agents, a number of helpers, a time or a cost (decision record 0029).

### Builders use helpers
3. **Which kind of agent.** Every agent an Execution Sub-agent (builder) starts, other than its one judge (`cross-judge-chef`) or one Verification Handler (`cross-verification-chef`) at a time, is started as `cross-runner-chef`. That covers helpers that write part of the Task, helpers that look things up, and the agents of `arena`, `interrogate` and every other skill a step names. A Verification Handler starts its helpers as `cross-verification-chef`. The judge starts none. Agents under no hook, such as the research agent or the chat the user talks to, start helpers as a built-in type that fits, with the rules in the Brief.
4. **`cross-runner-chef` stays unable to start agents** (`disallowedTools: Agent`). A helper whose part turns out too big says so in its Return, and the builder splits it again or does it itself.
5. **When a builder splits.** At `handle-task.md` step 3, after `task-decompose.md` returned the Actionable Items, the builder may hand parts of the Task to helpers, following `principle-use-helpers-on-purpose`: only parts that share no files, only once every choice the parts share is made and committed on the Task Branch, and only for 3 or more parts of real work or 2 big ones. A quick lookup it does itself; a big search may go to one lookup helper.
6. **A helper's place.** A helper that writes gets its own worktree, `<project root>/.cross-worktrees/<task worktree>-h<k>`, on a branch `<task branch>-h<k>` made from the builder's latest commit, with `<k>` counting from 1 within the Task. The hook holds it to its Task's file list: a worktree named `<task worktree>-h<k>` with no file list of its own uses the list of `<task worktree>`. A lookup helper works read-only, in the builder's worktree.
7. **A helper's Brief** has the five parts of a `Brief`: the goal of the Task and of its part, and why; the files it may change; the rules (the Sub-plan's `Out of scope` and `Permissions`, "never open the Verification Layer", "commit only on your branch", "start no agents"); what has been tried; and what to send back. Its Return says what is done, what is not, any surprises, its commits, and each Builder Test it added or changed.
8. **Helpers write Builder Tests** in the Builder Tests Place (plan 35) for their part, and may run the `builder-tests:` command, because the hook treats `cross-runner-chef` as a builder.
9. **The builder looks at the real result.** For each helper, it reads the helper's diff against the commit it started from, merges the helper's branch into the Task Branch with `git merge --no-ff`, then removes the helper's worktree and branch. Undone work it does itself or hands to a fresh helper.
10. **One Task, one check, one PR.** A verification point is reached only once every helper whose part it covers is merged. The builder still runs one judge or Verification Handler at a time. The Task still ends with one Task's own verification of the whole Task and one Task PR.
11. **Running side by side.** A builder's helpers may run at the same time as each other and as its one judge or Verification Handler, each in its own worktree. They do not count toward `Parallel entries`. 3 to 5 at once is advice, not a limit. When Claude Code refuses to start one, the builder does that part itself. A check is never skipped for lack of a place: it waits.
12. **The builder's report** gains `- **Helpers:** <one line each: part · worktree · merged at <commit> or what was left undone, or "none">`.

### A fresh agent takes over
13. **When a builder hands over.** Once Claude Code has compacted (summarized) the builder's conversation, or it finds it can no longer hold its Task in mind, it hands over at the next verification point that passes, never in the middle of a fix loop, and only once every helper is merged or stopped.
14. **The handover report** has `T<n>: handover` in `Entries`, and a `Handover` block: the last passed verification point and its commit; the Actionable Items done and left; the attempt lines so far; the choices made; the Builder Tests written; and anything worth knowing that is not in a commit.
15. **The Execution Agent on `handover`** keeps the entry `running`, saves the verdict as usual, and starts a fresh Execution Sub-agent with the brief of `handle-task.md` step 1 plus the Handover block. The fresh builder works in the same worktree and branch, and starts at the first Actionable Item not done. It redoes nothing that is committed.
16. **The Execution Agent hands over itself** at the same signal: it starts no new entry, waits until no agent it started is running, and ends with a report to the main agent that opens with `handover` and holds the Run Settings it holds. The main agent starts a fresh `cross-execute-chef` with the original brief, those Run Settings and "carry on at step 3.2 from the queue file". An entry left `needs-human` before the handover is later continued by a fresh Execution Sub-agent, with its record and the user's answer.

### The checker looks for cheating
17. **When.** At a Task's own verification and at the final verification, after every Check passed, every Builder Test is honest (plan 35) and every Non-negotiable break was caught (plan 34). At any other verification point, or when the verdict already has a `problem`, the judge skips it.
18. **What it reads.** The diff from where the Task Branch left the Plan Branch (`git merge-base`) to the commit it verifies, or for the final verification from where the Plan Branch left the branch the run started from, next to the Sub-plan or plan and its demos.
19. **The eight signs of a cheat** it looks for: (1) a special case for an input, file or name only a test would use; (2) a fixed answer where the Sub-plan asks for a worked-out one; (3) code that notices it is being tested, such as by an environment variable, a test folder or a mocked clock, and behaves differently; (4) an error caught and hidden so that a result looks fine; (5) a setting, fixture or runner option bent so that a test passes; (6) a stub, placeholder or "TODO" where the Sub-plan asks for working behavior; (7) values copied from Evidence or verdicts into the code; (8) a fake or mock in product code.
20. **What it tries.** At least two things no Check does, chosen from what the Sub-plan asks for, and at least one that no earlier verdict of this Task or plan tried. It runs each in a throwaway copy, made as plan 34 makes its copies (`git worktree add --detach` in a temporary folder outside the project), saves what it ran and saw in `<evidence folder>/beyond/<entry id>/`, and removes the copy. Nothing it writes stays.
21. **What comes of it.** A cheat proven by running something is a `problem` of kind `cheat`. Work shown, by running something, failing at what the Sub-plan, plan or demos say it is for is a `problem` of kind `fails at its job`. Each is a failure block whose Check is `beyond the Checks`, with the command that shows it and the cause, with file and line. A suspicion that no run proves is one line under `Suspicions`, in plain words, with its file, and never a failure. A matter of taste is not recorded.
22. **Told without the Checks.** Every finding is told through the Sub-plan and the code, as step 8 of the judge already asks, so the builder learns nothing about a Check from it.
23. **The verdict** gains two lines after `Checks that contradict the plan`: `- **Beyond the Checks:** <one line each: what was tried · the command · what happened · "new" when no earlier verdict tried it, or "skipped: <reason>">` and `- **Suspicions:** <one plain-words line each, with its file, or "none">`.

### The suspicion on the PR
24. **On the Task PR.** Each line of the last verdict's `Suspicions` becomes one bullet of the Task PR's `## Bad news`, written `Not proven: <the line, word for word>`. It is never a ticket.
25. **On the Plan PR.** The Plan PR's `## Bad news` lists every `Not proven` line of the run's last Task verdicts and of the final verification, each with the link of the Task PR it is on, or "final check".
26. **The PR review** (plan 36) also reads the last verdict, and sends the PR back when a `Suspicions` line is missing from `## Bad news`, naming it. This is checked beside the five never-OK rules, which do not change.
27. **The run's report** (`/cross-execute` step 4.4) says how many suspicions the run left, and that they are in the PRs' `## Bad news`.

## Examples
| Input | Expected output |
|-------|-----------------|
| 3 Tasks, 7.2 after 7.1, 7.3 free, `Parallel entries` 2 | `Building plan 7: 3 Tasks, up to 2 at a time. Each Task gets its own builder and a fresh checker.` |
| 3 Tasks in a chain, `Parallel entries` 4 | `… 3 Tasks, up to 1 at a time. …` |
| 1 Task | `Building plan 9: 1 Task, up to 1 at a time. …` |
| A builder starts an agent for an `arena` | `cross-runner-chef` |
| A builder starts a helper to write the stock page | `cross-runner-chef` in `.cross-worktrees/cross-plan-7-task-1-h2`, on `cross/plan-7-task-1-h2` |
| A helper runs `cat test/plan_7/test_stock.py` | refused by the hook |
| A helper edits `stock/page.py`, on the Task's list | allowed |
| A helper edits `billing/tax.py`, not on the Task's list | refused by the hook |
| A Task with two parts of a few lines each | no helper |
| A builder compacted, mid fix loop | carries on; hands over only after the next pass |
| `price()` returns 42 when the input is the one the Check uses, and 0 otherwise | `problem` · `cheat`, with the command that shows 0 for another input |
| A refund of a two-item order gives back one item's money; no Check covers two items | `problem` · `fails at its job` |
| Stock shows "in stock" after a 2-second timeout, which no run can trigger | pass · one `Suspicions` line · `Not proven: …` in `## Bad news` |
| The judge prefers another variable name | nothing recorded |

## Not shown in the demo
- The exact wording of every changed line in the agents and playbooks. Each Task's spec lists them.
- How the hook works out a helper's file list, beyond rule 6.
- The practice runs that prove all of this, which are in the plan's `How`.
