# Sub-plan: A fresh agent takes over

**plan-id:** 40  ·  **task-id:** 40.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 40.1

**After this you can:** run a long sample Task and see a fresh builder carry on after a passed check, on the same branch, with nothing redone, and the Execution Agent hand the run to a fresh one between entries.
**Worth attacking:** a handover must never happen in the middle of a fix loop or with a helper still running, the fresh builder must never redo committed work or lose the list of what was tried, and the Execution Agent must never hand over while an entry is `running`.

## Goal
A builder running out of room hands over at its next passed verification point, and the Execution Agent starts a fresh builder that carries on in the same worktree and branch from the Handover note. The Execution Agent hands over itself the same way, between entries, to a fresh Execution Agent started by the main agent.

## Why
- **Why the user wants this:** big jobs done by one agent lose quality near the end (goal 9).
- **Why this result:** [When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40), rule 7: a long job that can't be split is taken over by a fresh agent only when the first is running out of room, right after a step that passed its check. `principle-use-helpers-on-purpose` says the same.
- **Why this approach:** handing over only after a pass means the fresh agent starts from work a judge accepted. The queue file already holds the run's state, so a fresh Execution Agent can carry on from it, and Run Settings travel in the report, which is not a file (decision record 0004).

## Out of scope
- A fresh agent after a failed fix ([Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89)).
- Handover for judges, Verification Handlers and helpers, whose jobs are short.
- Measuring how full an agent's context is.

## Permissions
- Old Checks that freeze the text of a skill, agent, playbook or guide this Task changes may be changed to allow this Task's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
Rules 13 to 16 of `plan/plan-40/demos/01-one-build-with-helpers.spec.md` hold in `handle-task.md`, `/cross-execute` step 3.2 and `cross-execute-chef`, and `docs/task-life-cycle.md` says in one sentence that a long Task may change builders after a passed check.

### Final Verification
- `plan/plan-40/task-2-demos/01-the-handover.spec.md`: the Handover note, who does what on `handover`, and practice run 2. Made with the spec playbook.
- Slide 4 of `plan/plan-40/demos/01-one-build-with-helpers.slides.html` describes the result.
- Must-have 6 of the plan.
- Lines no rule here touches stay word for word.

## Current Delta
- `handle-task.md` step 4.5 (L59–64) goes on to the next item on a pass, with no check for room. Step 5.4's report (L84–95) knows only `done`, `needs-human` and `failed`. Step 6 (L97–100) resumes only with the user's answer. No step tells a fresh builder how to take over.
- `/cross-execute` step 3.2 item 3 (L158) records a report's status with no `handover` case, and step 1.4 (L58) has the main agent only pass questions and answers.
- `agents/cross-execute-chef/AGENT.md` has no bullet for running out of room.
- `docs/task-life-cycle.md` describes one builder per Task.

## How
- **`handle-task.md` step 4.5, on a pass:** "**Running out of room.** If Claude Code has compacted your conversation, or you can no longer hold the Task in mind, and every helper is merged or stopped, stop here and report `handover` (step 5.4). Never do this inside the fix loop. (`principle-use-helpers-on-purpose`)"
- **`handle-task.md` step 5.4:** `Entries` allows `T<n>: handover`, and the report gains, only then:

  ```md
  - **Handover:** after <item>, at <commit>, verdict <pass or pass with expected failures>
    - **Done:** <items>
    - **Left:** <items, in order>
    - **Tried:** <the attempt lines so far, or "none">
    - **Choices made:** <each, and why, or "none">
    - **Builder Tests:** <each file added or changed, or "none">
    - **Worth knowing:** <what is not in a commit, or "nothing">
  ```
- **`handle-task.md` step 8, "When You Take Over":** a fresh Execution Sub-agent whose brief holds a Handover block reads the Sub-plan and plan as in step 2.1, works in the existing worktree and branch, checks that the branch tip is the Handover's commit, rebuilds its to-do list from `Left`, and goes on at step 4 with the first item left. Its report covers the whole Task.
- **`/cross-execute` step 3.2 item 3:** "On `handover`, keep the entry `running`, save its verdict, and start a fresh Execution Sub-agent with the brief of `handle-task.md` step 1 plus the Handover block."
- **`cross-execute-chef`** gains one bullet: "**Running out of room.** Once Claude Code has compacted your conversation, start no new entry, wait until no agent you started is running, and end with a report to the main agent that opens with `handover` and lists the Run Settings you hold. A `needs-human` entry is later continued by a fresh Execution Sub-agent with its record and the answer, because a fresh you cannot resume another's sub-agent." (`principle-use-helpers-on-purpose`)
- **`/cross-execute` step 1.4,** in the sentence on what the main agent does: "On a `handover` report, start a fresh `cross-execute-chef` with the same brief, the Run Settings from the report, and 'carry on at step 3.2 from the queue file'."
- **`docs/task-life-cycle.md`** gains one sentence after its first paragraph.
- **Proof:** text Checks for every changed line; practice run 2 of the plan.

### How out of scope
- Starting the fresh builder on a different model.
- A handover note saved as a file. It lives in the report and the brief only, like every other report.

## Context
- [auto-yes] 🟡 (agreed, but unsure) The signal for running out of room is Claude Code compacting the conversation, or the agent's own judgment; a guess, no research.
- [auto-yes] 🟡 (agreed, but unsure) The Execution Agent hands over too, only when nothing it started is running.
- [later plans] [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89) may reuse the `Tried` part of the Handover block for its fresh agent after a failed fix.

## Other Specs
- A fresh builder that finds the branch tip is not the Handover's commit reports `needs-human` with both commits, and changes nothing.
- A handover does not reset or add fix attempts: the next verification point starts with the brief's full count, as every new point does today.
- In practice run 2, the test brief's "treat your conversation as compacted after verification point 2" stands in for real compaction, which can't be forced on cue.
