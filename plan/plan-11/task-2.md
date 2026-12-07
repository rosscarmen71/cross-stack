# Sub-plan: Rewrite the standards playbook and add its template

**plan-id:** 11  ·  **task-id:** 11.2  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 11.1 (plan 18 must also be done first)


## Goal
`conjure-standards.md` researches Standard Practice camp by camp, at three levels, and `templates/standards.md` lays out the report the way the approved demos show.

## Why
- **Why the user wants this:** The user often has to decide what to build and wants to compare their idea with standard practice, or learn the standard practice while brainstorming. Many topics have a few common approaches, not one, so the research must sort them into schools of thought.
- **Why this result:** The tables are for a quick overview, and the text must explain everything as if the tables weren't there.
- **Why this approach:** Plan 18 owns the shared parts, because it already covers the other Output Types. ADR 0016 records the Camp Challenger, and ADR 0020 the separate template files.

## Out of scope
- `SKILL.md` (Task 11.1).
- The scope playbooks and every shared rule, including the Camp Challenger, source tags, stale rule and word caps (plan 18).
- Every other `conjure-*` playbook and template.

## Permissions
- None beyond the plan's.


## Final State
A `standards` researcher looks for the camps first, then for formal standards and de facto conventions. The Research Agent writes the section from `templates/standards.md`, and the result looks like the five sample reports.

### Final Verification
- `plan/plan-11/task-2-demos/01-report-shape.html` (+ `01-report-shape.spec.md`). Shows which shape a report takes, from what the search found and what the question asks. Made with the `decision-tree` playbook.
- `plan/plan-11/demos/01-sample-reports.slides.html` and `plan/plan-11/demos/02-terminal-report.slides.html`, with their spec files. The finished report, for all five shapes. Made with the `slides` playbook.
- The plan's Final Verification rules 1–11 and 13, as `templates/standards.md` and `conjure-standards.md` state them.
- **N1, N2, N4, N7, N12 and N13 (non-negotiable)**, worded as in the plan. **Verify by:** the report checker passes the five files in `plan/plan-11/demos/02-terminal-report.samples/` and fails copies with one rule broken, and a text check finds each rule in the playbook or the template.
- `conjure-standards.md` keeps its four sections: When To Use, Steps, Output Shape and Checks. When To Use names the same triggers as `SKILL.md` step 3.4.
- `## Output Shape` is a one-line pointer to `templates/standards.md`, which includes one filled-in example: `3-decision-compare.md`.
- **N9 (non-negotiable).** No other `conjure-*` playbook is edited. **Verify by:** a diff against the Baseline taken after plan 18.


## Current Delta
- `skills/cross-research/playbooks/conjure-standards.md` finds only formal and de facto standards. It has no camps, Camp Status, levels or Compare Mode, and its Output Shape is inline.
- `skills/cross-research/playbooks/templates/standards.md` does not exist. Plan 18 creates the folder.
- `test/plan_5/test_task_2_conjure.py` pins the old `standards` Steps and Output Shape.


## How 
- **Search order in Steps:** list the candidate camps; search each one; search "A vs B" and "criticism of A"; then standards bodies (IETF, W3C, ISO, ECMA) and official vendor specs; then the dominant tools' docs.
- **Level:** step 1 sets it from the question's wording. Options or a choice → decision. How a kind of thing is built or structured → in between. Otherwise → field.
- **Compare Mode:** the template says that the Research Agent writes `#### Your plan vs. standard` after the Link Checker, and only for a part marked `compare`. The researcher never sees the plan (N6).
- **Shared rules are not repeated.** Point to the scope playbook for confidence, source tags, the stale rule, word caps, the TL;DR and the Link Checker (ADR 0009).
- **Template style:** follow the files plan 18 puts in `templates/`.
- **N5 (non-negotiable).** No Check or Evidence run calls `/cross-research` or starts `cross-research-chef`. Checks read text. **Verify by:** a Judge confirms that no Check starts either one.

### How out of scope
- Updating the plan 5 Checks and building the report checker. A Verification Handler does both (ADR 0005).


## Context
- [scope] Requests come at three levels: field-wide, how a specific kind of thing is generally built, and one specific decision.


## Other Specs
- Use the terms in `GLOSSARY.md`: Standard Practice, School of Thought, Camp Status, Compare Mode, Kind, Camp Challenger.
