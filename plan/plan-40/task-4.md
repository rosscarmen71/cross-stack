# Sub-plan: What the build tells you

**plan-id:** 40  ·  **task-id:** 40.4  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 40.3

**After this you can:** start a sample build and read its opening line, and see an unproven suspicion as a `Not proven` line on its Task PR and on the Plan PR, with a PR that drops it sent back.
**Worth attacking:** the opening line must never guess (a total of agents, a time), its numbers must match the run, and a builder must not be able to drop a suspicion from its PR unnoticed.

## Goal
`/cross-execute` opens with one line about the run: how many Tasks, how many at a time, and a builder and fresh checker for each. Every unproven suspicion in a verdict reaches the user as a `Not proven: …` line in the Task PR's and the Plan PR's `## Bad news`, the PR review sends back a PR that leaves one out, and the run's report says how many there are.

## Why
- **Why the user wants this:** it is unclear who does what (goal 9), and cheating must be avoided at all costs.
- **Why this result:** [When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40) rule 17: a build starts by saying only what's certain. [Grill: Which steps follow the two agent principles?](https://github.com/rosscarmen71/cross-stack/issues/66) decision 5: a suspicion without proof passes and is one line on its PR, never a ticket.
- **Why this approach:** `## Bad news` is always first and shown only when there is something, so plan 36's settled layout does not change. The PR review already exists and already reads the verdicts, so it is the cheapest guard against a dropped line; the maker of a PR never has the last word on it.

## Out of scope
- The PR's look, its parts and the five never-OK rules (plan 36).
- A ticket for a suspicion.
- Telling the user anything about helpers at the start.

## Permissions
- Old Checks that freeze the text of a skill, agent, playbook, template or guide this Task changes may be changed to allow this Task's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
Rules 1, 2 and 24 to 27 of `plan/plan-40/demos/01-one-build-with-helpers.spec.md` hold in `/cross-execute` steps 1.4 and 4.4, the PR template, `shipping.md` and the judge's "Reviewing A PR", and `docs/when-it-asks-you.md` says where suspicions appear.

### Final Verification
- `plan/plan-40/task-4-demos/01-the-opening-line-and-the-pr.spec.md`: the opening line's numbers, the `Not proven` line on both PRs, the review's send-back, and the run's report. Made with the spec playbook.
- Slides 1 and 7 of `plan/plan-40/demos/01-one-build-with-helpers.slides.html` describe the result.
- Must-haves 5 (the PR part) and 7 of the plan.
- Lines no rule here touches stay word for word.

## Current Delta
- `/cross-execute` step 1.4 (L58) starts the Execution Agent without a word about the run. Step 4.4 (L196–202) lists no suspicions.
- `skills/cross-execute/templates/pr.md` (plan 36): `## Bad news` is "Only if there is any, such as hard to undo"; the Plan PR's `## Bad news` collects nothing from the Tasks.
- `agents/cross-judge-chef/AGENT.md` "Reviewing A PR" (plan 36) checks the five never-OK rules only, and does not read the verdict.
- `skills/cross-execute/playbooks/shipping.md` gathers no suspicion for the Plan PR.
- `docs/when-it-asks-you.md` L63–65 describes the final report without suspicions.

## How
- **`/cross-execute` step 1.4,** before "Spawn `cross-execute-chef`": "Tell the user, in one line: `Building plan <id>: <n> Tasks, up to <k> at a time. Each Task gets its own builder and a fresh checker.` `<n>` counts the Tasks of the run, with those added in step 1.2. `<k>` is the smaller of `Parallel entries` and the most Tasks of the run none of which depends on another, directly or through others. Say nothing else about agents (decision record 0029)."
- **The PR template:** the `## Bad news` row and block of the Task PR gain "Each line of the last verdict's `Suspicions`, as `Not proven: <the line, word for word>`"; the Plan PR's `## Bad news` gains "every `Not proven` line of the run, each with its Task PR link, or 'final check'". (`principle-maker-never-has-the-last-word`)
- **"Reviewing A PR"** gains one sentence: it also reads the last verdict of the PR's entry in `plan/plan-<id>/verdicts/`, and for the Plan PR every Task's last verdict, and sends back `missing suspicion: <line>` for each `Suspicions` line not in `## Bad news`. The five never-OK rules do not change.
- **`shipping.md`** gains one sentence: gather each Task's last `Suspicions` line from `plan/plan-<id>/verdicts/`, with its Task PR link, and the final verification's, for the Plan PR's `## Bad news`.
- **`/cross-execute` step 4.4** gains one bullet: the number of suspicions the run left, and that they are in the PRs' `## Bad news`.
- **`docs/when-it-asks-you.md`** gains one sentence by the final report.
- **Proof:** text Checks for every changed line; must-have 7 in practice runs 1 and 2, and the PR part of practice run 3, of the plan.

### How out of scope
- A new PR part, or a comment on the PR, for suspicions.
- A number of helpers or agents in the opening line.

## Context
- [auto-yes] 🟡 (agreed, but unsure) The suspicion goes in `## Bad news`, and the PR review sends back a PR that leaves one out.
- [auto-yes] The opening line's exact words, with `<k>` from `Parallel entries` and the Road Map.
- [order] Plan 36 adds the template, the PR review and the Plan PR tour this Task changes.

## Other Specs
- Without a remote or `gh`, no PR is opened (plan 36 rule 6); the `Not proven` lines still go in the saved descriptions in `plan/plan-<id>/prs/`.
- A suspicion from a verdict that a later passing verdict of the same Task no longer has is not carried: only the last verdict of each Task counts.
