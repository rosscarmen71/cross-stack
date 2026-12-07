# Sub-plan: Shared schools-of-thought rule

**plan-id:** 18  ·  **task-id:** 18.1  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** none

## Goal
Make both scope playbooks look for camps in every Output Type, open every section with a `Kind:` line, and keep camps apart from factual conflicts.

## Why
- **Why the user wants this:** The user often decides what to build and wants to compare it with what is normal. Many topics have a few common approaches rather than one best practice.
- **Why this result:** The reader sees at once whether a topic is settled, and is never given one winner where practitioners really differ.
- **Why this approach:** The scope playbooks are the one place every report's shared rules live (ADR 0009). A check on another model catches missed camps more cheaply than a debate (ADR 0016).

## Out of scope
- Every `conjure-<type>.md` file and every template (18.2, 18.3).
- `SKILL.md` and the Research Agent's definition (18.4).
- Everything specific to `standards` (plan 11).

## Permissions
- Never run `/cross-research` or start `cross-research-chef`, in a Check, a demo or an Evidence run, until the user says it is ready.
- Never create, change or delete `skills/cross-research/playbooks/conjure-prototypes.md`.

## Final State
`scope-broad.md` and `scope-narrow.md` carry the same shared rules for camps, the Kind line, the Camp Challenger and source tags. They still differ only in their part ending, source counts and word cap.

### Final Verification
- `plan/plan-18/task-1-demos/01-kind-tree.html` (+ `01-kind-tree.spec.md`). How a section gets its Kind, as a tree to click through. Made with the `decision-tree` playbook.
- Both files state every path of the tree, worded the same.
- Both files list "Camps" as a point outcome beside "Conflict", with the test "Could both sides be right under different conditions?".
- Both files start one Camp Challenger per part, after the researchers and before the Link Checker, as the spec's Rules say. Both carry its prompt and its two report lines.
- Word caps are 700 in `scope-narrow.md` and 1,200 in `scope-broad.md`, and 400 and 900 no longer appear as caps.
- A narrow part with camps cites ≥ 2 independent sources per camp and ≤ 10 in total. The 3–6 and 8–15 ranges otherwise stay.
- Every source shows a fine tag after its band, such as `primary (official docs)`, and `· vendor` when a vendor writes about its own product.
- The researcher prompt pastes the type's template after its playbook when it has one, and asks for camps and whether any were found.
- The three clarify gates, the Link Checker, the 8-word rule on `Context:`, Finding ids, confidence labels and notices are unchanged, except for the stale rule below.
- In steps 8 and 9 and the Checks of both files, a formal standard is `⚠ stale` only once a newer one replaces it, whatever its age. Every other source keeps the 36-month rule.

## Current Delta
- Step 4 starts exactly one researcher per Output Type, and its prompt does not ask for camps or include a template.
- There is no agent between the researchers and the Link Checker.
- Step 8 has 8 outcomes. Its Conflict outcome always names a stronger side, and there is no outcome for camps.
- Step 9 gives only the band for a source.
- Steps 8 and 9 and the Checks mark every source older than 36 months as `⚠ stale`, including a standard that is still in force.
- Steps 14 and 15 and the Checks hold today's source ranges and the 400 / 900 caps.
- `scope-broad.md` names camps only in its Map of the field ending. `scope-narrow.md` never mentions them.

## How
- Change only the lines that conflict with or are missing from these rules. Do not rewrite either file.
- Word every shared rule the same in both files (ADR 0009).
- Step 4 gets one exception: when a `conjure-<type>.md` has a `## Researchers` section, the Research Agent follows that section instead of starting one researcher. It leaves that section out of the text it pastes into researcher prompts. Only best-practices will have one (18.3).
- The Camp Challenger's Findings are numbered with the others and go through the same Link Checker.
- Step 8's count changes from 8 outcomes to 9.
- Update each file's Output Shape and Checks so that they match the changed steps.

### How out of scope
- Which phrases lead to best-practices (18.4).

## Context
- [how] Plan 11 decided the Camp Challenger, the source tags and the stale rule for formal standards. This Task carries them out, and plan 11 relies on them.

## Other Specs
- ADRs 0009, 0016 and 0017.
- The Checks in `test/plan_5/test_task_1_scope.py` pin the old caps and counts. A Verification Handler updates them, never this Task (ADR 0005).
