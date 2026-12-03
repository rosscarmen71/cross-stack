# Sub-plan: First Blind Cases

**plan-id:** 10  ·  **task-id:** 10.3  ·  **Date:** 2026-12-03  ·  **Status:** writing in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 10.1


## Goal
Run replay on this repo for ADRs 0009, 0010 and 0011: build their Blind Cases and `key.md`, get each case approved by the user, and replay them once as plan 10's proof case (a).

## Why
- **Why the user wants this:** Inherited from plan 10: not given yet.
- **Why this result:** Inherited from plan 10: not given yet.
- **Why this approach:** Inherited from plan 10: not given yet.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Blind Cases for any other ADR.
- Acting on any result: no ADR, principle, plan or skill changes, whatever the replay finds.
- Saving the report in the repo; it stays in the system temp folder.

## Permissions
- None beyond plan 10's `permissions`.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`docs/design/replay/` holds an approved Blind Case for each question ADRs 0009, 0010 and 0011 settled, plus `key.md`; seven are proposed below. One replay run on them has produced a report with a result for every case.

### Final Verification
- Demos: none yet; to be built with the user before the status moves to `draft`.
- The proposed split, confirmed when each case is approved:

  | Case | ADR file | Question | Options |
  |------|----------|----------|---------|
  | 01 | `0009-research-rules-live-in-the-scope-playbooks-and-a-link-checker-verifies-citations.md` | Where do the rules every research report must follow live? | 3 |
  | 02 | `0009-research-rules-live-in-the-scope-playbooks-and-a-link-checker-verifies-citations.md` | Who checks that each cited link supports its claim? | 2 |
  | 03 | `0010-building-to-learn-lives-in-cross-prototype-not-research.md` | Which skill builds working code to learn during planning? | 2 |
  | 04 | `0010-building-to-learn-lives-in-cross-prototype-not-research.md` | What happens to the throwaway prototyping step used during execution? | 2 |
  | 05 | `0011-best-options-reads-arena-and-interrogate-and-proves-attacks-with-evidence.md` | Is the filter for offered options a skill or a principle? | 2 |
  | 06 | `0011-best-options-reads-arena-and-interrogate-and-proves-attacks-with-evidence.md` | Does it reuse the two existing skills it draws on by reading them or by changing them? | 2 |
  | 07 | `0011-best-options-reads-arena-and-interrogate-and-proves-attacks-with-evidence.md` | Does it run once per question or once per round of questions? | 2 |

  This table is for the plan's readers only. The cases themselves never use these file names, and the questions are reworded as each case's `**Problem:**`.
- Each case follows plan 10 rule 3 and was approved by the user before its first replay (plan 10 rule 5).
- `key.md` lists each case with its ADR file name, its question, its option order and the chosen letter, and nothing else.
- The report has a row for each approved case (plan 10 rule 13a), and the rows for ADR 0011's cases note that plan 7 changed `arena` and `interrogate` after that ADR was written.
- **NN · Replay only reports.** `git status` after the run shows changes only in `docs/design/replay/`. **Verify by:** `git status`.
- **NN · Blind means blind.** No replay sub-agent read a file outside its temp folder. **Verify by:** the tool calls in the run's transcripts.


## Current Delta
- `docs/design/` does not exist. (plan 10 gap 6)
- ADRs 0009, 0010 and 0011 each settle more than one question, with 3, 2 and 3 Considered Options. (plan 10 gaps 3, 4)
- Plan 8's `permissions` remove every file a `/cross-design` proof run writes on this repo; whether these cases stay needs the user's word. (plan 10 proof runs)


## How 
- Build the cases with replay's own steps from Task 10.1, so this Task also proves them. (plan 10 gap 4)

### How out of scope
- Shipping, retries and when to ask the user (Run Settings, ADR 0004). The approval of each case is a step of the replay mode, not a Run Setting.


## Context
- None given yet.


## Other Specs
- Plan 10: `plan/plan-10.md`.
- ADRs: `docs/adr/0009-research-rules-live-in-the-scope-playbooks-and-a-link-checker-verifies-citations.md`, `docs/adr/0010-building-to-learn-lives-in-cross-prototype-not-research.md`, `docs/adr/0011-best-options-reads-arena-and-interrogate-and-proves-attacks-with-evidence.md`.
