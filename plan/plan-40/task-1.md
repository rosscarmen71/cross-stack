# Sub-plan: Builders use helpers

**plan-id:** 40  ·  **task-id:** 40.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none

**After this you can:** build a sample Task with three separate parts and watch the builder start three `cross-runner-chef` helpers in their own worktrees, read and merge their work, and get one check and one PR, while the hook refuses a helper's look at a Check and its edit outside the Task's files.
**Worth attacking:** a helper must never reach a Check by any tool or command, a helper worktree must never be left without a file list, and the builder must never ask for a verification before every helper of that part is merged.

## Goal
A builder in `/cross-execute` may hand separate parts of its Task, and big lookups, to helpers started as `cross-runner-chef`, each writing helper in its own worktree held to the Task's file list by the hook, and merges their work before one check of the whole Task. A Verification Handler starts its helpers as `cross-verification-chef`.

## Why
- **Why the user wants this:** big jobs done by one agent lose quality near the end, and agents that should delegate are blocked. The user wants helpers used to their maximum reasonable capacity (goal 9, [When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)).
- **Why this result:** [Grill: Which steps follow the two agent principles?](https://github.com/rosscarmen71/cross-stack/issues/66), decision 7: a builder may split its Task between helpers, who can't see the hidden tests either, and it is still one PR and one fresh check of the whole Task. Decision record 0018: a helper is started as a kind of agent with the same block built in. [Grill: Which old decision records and words still need to change?](https://github.com/rosscarmen71/cross-stack/issues/71) left which kind to this plan.
- **Why this approach:** `cross-runner-chef` already carries the builder's hook and cannot start agents, so widening it adds no new file and no new install step. Own worktrees keep one helper's half-done work from breaking another's runs. The builder reads each diff because whoever hands work out looks at the real result.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Handover when an agent runs out of room (40.2), the judge's hunt (40.3), the opening line and suspicions on PRs (40.4).
- Helpers in `/cross-plan`, the interviews, `/cross-research`, `/cross-map` and `/cross-mode`.
- Changing the text of `principle-use-helpers-on-purpose`.
- A new agent definition.

## Permissions
- Old Checks that freeze the text of a skill, agent, hook, playbook or guide this Task changes may be changed to allow this Task's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
Rules 3 to 12 of `plan/plan-40/demos/01-one-build-with-helpers.spec.md` hold in `/cross-execute`, its playbooks, the four agents and the hook, and the README, `docs/architecture.md` and the agents drawing say what `cross-runner-chef` now is.

### Final Verification
- `plan/plan-40/task-1-demos/01-the-helper-and-the-hook.spec.md`: the changed lines, the hook's new rule and its sample calls, and practice run 1. Made with the spec playbook.
- Slides 2 and 3 of `plan/plan-40/demos/01-one-build-with-helpers.slides.html` describe the result.
- Must-haves 1, 2 and 3 of the plan.
- Lines no rule here touches stay word for word (the plan's Must-have 8).

## Current Delta
- `agents/cross-runner-chef/AGENT.md` L3 and L18: "for one `arena` or `interrogate`". L22: "you start no agents" with no word on a part too big.
- `agents/cross-execute-sub-chef/AGENT.md` L22: the only agents it may start are one judge or Verification Handler at a time, and those of one `arena` or `interrogate`.
- `agents/cross-verification-chef/AGENT.md`: no kind named for its helpers, while `/cross-verification` L103 lets it fan batches out.
- `agents/cross-execute-chef/AGENT.md` L33 and `skills/cross-execute/SKILL.md` L149: the agents a sub-agent starts that do not count toward `Parallel entries` leave out helpers.
- `agents/hooks/guard-verification-layer.py` `load_file_list` (L112–125): a worktree named `<task worktree>-h<k>` has no file list. Docstring L11–13: "an agent an Execution Sub-agent starts for arena or interrogate".
- `skills/cross-execute/playbooks/handle-task.md` L17–18 "One agent of your own at a time"; step 3 (L42–46) has no split; step 5.4's report (L84–95) has no `Helpers` line.
- `feature.md` L8 and L17, `bug-fix.md` L8 and L14, `refactoring.md` L16: the builder does it "yourself", and "the only agents you start are the ones `handle-task.md` allows".
- `README.md` L58, L90 and L225, `docs/architecture.md` L23, `docs/images/agents.svg` (drawn by `docs/images/build.py`): `cross-runner-chef` is only for `arena` and `interrogate`, and the drawing shows no helper.

## How
- **`cross-runner-chef`** gets the description of the plan's How, and L18 becomes "An Execution Sub-agent of one run of `/cross-execute` started you as its helper: for one part of its Task, a lookup, or one agent of an `arena`, `interrogate` or other skill a step names. Do what your brief asks, in the folder it names, and commit only on the branch it names." L22 keeps "you start no agents" and adds "If your part is too big to do well alone, say so in your Return; your builder splits it." Plan 35's change to "You never write tests" stays. (`principle-use-helpers-on-purpose`)
- **The hook:** in `load_file_list`, when no file list matches `worktree` and `worktree` matches `^(.+)-h\d+$`, load the list of the first group. The docstring's `cross-runner-chef` line says "every agent an Execution Sub-agent starts, other than its judge or Verification Handler". Nothing else changes.
- **`handle-task.md` Rules:** "One agent of your own at a time" becomes "**The agents you start.**" with the three cases of the plan's How, and the sentence that keeps two judges from running Checks over each other stays.
- **`handle-task.md` step 3** gains item 4, "**Hand out parts.**", as rules 5 to 10 of demo 01 and the plan's How say, with the three git commands, and item 5: a lookup helper for a big search, read-only, in your worktree. (`principle-use-helpers-on-purpose`)
- **`handle-task.md` step 5.4** gains `- **Helpers:** <one line each: part · worktree · merged at <commit> or what was left undone, or "none">`.
- **`cross-execute-sub-chef` L22:** "The agents you may start are one judge (`cross-judge-chef`) or one Verification Handler (`cross-verification-chef`) at a time, and any helper, lookup or `arena` or `interrogate` agent as `cross-runner-chef`, as your playbook says. Your hook does not cover the agents you start, and `cross-runner-chef` carries the same hook as you."
- **`cross-verification-chef`** gains one bullet: "**Helpers:** start every helper as `cross-verification-chef`, so the same hook holds it (decision record 0018)."
- **Parallel entries:** `/cross-execute` L149 and `cross-execute-chef` L33 add "its helpers" to the agents a sub-agent starts that do not count.
- **The Execution Playbooks:** `feature.md` L8 "You own the design. Plan, review, verify. Build it yourself, or hand separate parts to helpers as `handle-task.md` step 3 says (`principle-use-helpers-on-purpose`)." L17 "Write the code yourself" becomes "Write the code, yourself or through helpers". `bug-fix.md` L8 "Do the investigation and the fix yourself, or hand a big search to a lookup helper, as `handle-task.md` allows." L14 "Make the fix yourself" becomes "Make the fix". `refactoring.md` L16 "Make the mechanical edits yourself" becomes "Make the mechanical edits, yourself or through helpers for separate files". Every other line stays.
- **Guides:** the README row becomes "A helper a Sub-agent starts: part of its Task, a lookup, or an `arena` or `interrogate` agent | `cross-runner-chef` | only in its own worktree or scratch folder, on the Task's files | never, and never reads them | never"; L90's folder line and L225's Status line say the same in a few words. `docs/architecture.md`'s Runner row becomes "Helper". `docs/images/build.py` draws helpers under the Execution Sub-agent in `agents.svg`, with no label overlapping.
- **Proof:** hook Checks with sample calls from `cross-runner-chef` in `cross-plan-7-task-1-h1`, in both layouts; text Checks for every changed line; practice run 1 of the plan.

### How out of scope
- Letting a builder write a narrower file list for each helper. The Task's whole list is enough, because the parts share no files and the builder reads each diff.
- A helper of a helper.

## Context
- [order] Plans 34, 35 and 36 change `handle-task.md`, `cross-execute-sub-chef`, `cross-runner-chef` and the hook first. Match each line here by what it says, not by today's line number.
- [auto-yes] 🟡 (agreed, but unsure) The helper kind is `cross-runner-chef`, widened in place; see the plan's Context.
- [auto-yes] 🟡 (agreed, but unsure) Each writing helper works in its own worktree; see the plan's Context.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Other Specs
- A helper that Claude Code refuses to start is not retried: the builder does that part itself, and says so in its report's `Helpers` line.
- A helper that returns with its part undone leaves its branch unmerged; the builder deletes it after taking what it can use, and the `Helpers` line says what was left.
- A merge of a helper branch that conflicts means two parts shared a file: the builder follows `merge.md` and notes it under `Notes for road map evolution`.
