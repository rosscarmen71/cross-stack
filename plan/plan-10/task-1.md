# Sub-plan: Write the replay mode

**plan-id:** 10  ·  **task-id:** 10.1  ·  **Date:** 2026-12-03  ·  **Status:** writing in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none (plan 10 itself waits for plans 6, 7, 8 and 9 to be `done`; plan 8 Task 8.2 creates the files this Task extends)


## Goal
Add replay as the third mode of `/cross-design`: a new playbook, `replay.md`, that splits past decisions into Blind Cases, gets each approved, has sealed fresh sub-agents decide them, compares the picks with the answer key and records the user's choice on each disagreement, plus the changes to `SKILL.md` and `report.md` that let the skill offer the mode and report it.

## Why
- **Why the user wants this:** Inherited from plan 10: not given yet.
- **Why this result:** Inherited from plan 10: not given yet.
- **Why this approach:** Inherited from plan 10: not given yet.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- The Blind Cases for ADRs 0009, 0010 and 0011 and `key.md` (Task 10.3).
- `GLOSSARY.md` and `docs/skill-catalogue.md` (Task 10.2).
- Any change to the audit or design-first steps in `audit.md` and `design-first.md`.
- Any change to `principle-deep-modules` or to any ADR.
- Any change to `skills/third-party/matt_pocock/`.

## Permissions
- None beyond plan 10's `permissions`.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`skills/cross-design/SKILL.md` offers three modes and runs `skills/cross-design/playbooks/replay.md` for replay. `replay.md` holds every replay step: list replayable ADRs, ask which to replay, split each into Blind Cases or reuse approved ones, get new ones approved, run 3 sealed sub-agents per case, compare with `key.md`, ask on each Disagree and write the report. `skills/cross-design/playbooks/report.md` describes the Replay section. Nothing else in `skills/cross-design/` changes.

### Final Verification
- Demos: none yet; to be built with the user before the status moves to `draft`.
- `SKILL.md` names `replay.md` without repeating its steps (plan 10 rule 1). Its mode list, its playbook choice, the list of files a run may change and its ending lines also cover replay: a replay run may change only `docs/design/replay/`, ends at a report, and ends with the offers in plan 10 rule 10 instead of "Turn this into a plan with `/cross-plan`?".
- `replay.md` lists, in order:
  1. Find the replayable ADRs: every file in `docs/adr/` with a `## Considered Options` section, named by file name; the others are listed as "not replayable: no Considered Options". With none, say "nothing to replay" and stop (plan 10 rules 2, 13b).
  2. Ask which to replay; build nothing until the user picks (plan 10 rule 2).
  3. For each pick, reuse its approved Blind Cases from `docs/design/replay/`, or split its decision into the questions it settles and build one case per question, as plan 10 rule 3 describes. Save each as the next free `case-<nn>.md` and add its ADR file name, question, option order and chosen letter to `key.md` (plan 10 rules 3, 4, 6).
  4. Check each new case before showing it: no ADR title or file name, no decision marker ("we chose", "because", "instead"), no reasons for or against any option, every option in the same shape. A case that fails is rewritten, never shown (plan 10 rules 3, 13c).
  5. Ask "Approve this Blind Case? It must not hint at which option the ADR chose. (yes/no)". On "no", ask what gives it away, rewrite and ask again (plan 10 rule 5).
  6. For each approved case, start 3 fresh sub-agents, each in a new temp folder holding only the inputs plan 10 rule 7 lists, with the case text pasted into the folder as `case.md`, no user-level or project skills and no memory loaded, and a tool that reads only that folder. Each answers with one letter or "none of these" plus one line, and one line naming the rule that decided it. They use the parent model (plan 10 rule 7).
  7. The majority answer is the pick; no majority is Unclear. Compare with `key.md`: Agree, Disagree or Unclear (plan 10 rules 8, 9).
  8. On each Disagree ask "The rule needs work, the old call is worth reopening, or neither? (rule/reopen/neither)" with a one-line reason; "reopen" is written with plan 8's callout, "contradicts ADR-00xx, but worth reopening because…", using the ADR's file name (plan 10 rule 10).
  9. Write the report and end with the offers: `/cross-plan` for each "rule", an audit for each "reopen" (plan 10 rules 10, 11).
- `report.md` gains a "Replay" section: a table with case name, ADR file name, the ADR's letter, the 3 picks, the result and the rule named, then the user's choice and reason for each Disagree. A replay run renders the page with that section only (plan 10 rule 11).
- **NN · Blind means blind.** Each sub-agent starts with no skills or memory loaded, its temp folder holds only the files plan 10 rule 7 lists, and its only tool reads that folder. **Verify by:** the tool calls and loaded context in the transcripts of plan 10 proof case 13a, and step 6 of `replay.md`.
- **NN · Minimal edits.** In `SKILL.md` and `report.md`, only the lines named above and the new Replay section change. **Verify by:** `git diff` of each file against the Task's start.


## Current Delta
- After plan 8 (Task 8.2), `skills/cross-design/` has `SKILL.md`, `audit.md`, `design-first.md` and `report.md`, with two modes. There is no replay mode, and `SKILL.md`'s file list and ending fit only audit and design-first. (plan 10 gap 2)
- `docs/adr/` has 14 files with `## Considered Options` and 2 without; two files share 0013. (plan 10 gap 3)
- ADR file names, titles and opening paragraphs state their decision, and many decisions settle several questions at once. (plan 10 gap 4)
- `GLOSSARY.md` and the repo show the choices of ADRs 0009, 0010 and 0011. (plan 10 gap 5)


## How 
- Replay steps go only in `replay.md`; `SKILL.md` names it. (plan 10 gap 2)
- ADRs are always named by full file name. (plan 10 gap 3)
- Blind Cases are split by question, rewritten in neutral words and checked before the user sees them. (plan 10 gap 4)
- Each sub-agent is sealed in a temp folder with only its inputs, and uses the parent model. (plan 10 gap 5)
- **NN · Nothing installed, no internet.** No new package or lock file, and the report makes no external request. **Verify by:** the diff has no dependency files; `report.md` has no `http` reference.

### How out of scope
- Shipping, retries and when to ask the user during a run (Run Settings, ADR 0004).


## Context
- None given yet.


## Other Specs
- Plan 10: `plan/plan-10.md`.
- Plan 8 Task 8.2: `plan/plan-8/task-2.md` (writes `skills/cross-design/` first).
- `docs/adr/0013-smallest-change-inside-a-module-deep-at-the-seams.md`.
