# Sub-plan: Write the scope playbooks

**plan-id:** 5  ·  **task-id:** 5.1  ·  **Date:** 2026-12-02  ·  **Status:** done

>Note: marked `done` by the user on 2026-12-02. The 105 Evidence-run Checks (`test/plan_5/test_research_run.py`) were not run because `/cross-research` is not ready yet; run them once it is.


**depends-on:** none


## Goal
Write `skills/cross-research/playbooks/scope-narrow.md` and `scope-broad.md` so that they hold the run method for one part (researcher sub-agents per Output Type, then a fresh Link Checker) and every rule shared by all research reports.

## Why
- **Why the user wants this:** not given (plan 5, step 1.1)
- **Why this result:** not given
- **Why this approach:** the shared rules live in the scope playbooks because the brief always lists exactly one scope playbook per part (ADR 0008, ADR 0009). The user accepted this without giving a further reason.


## Out of scope
- The 7 `conjure-*.md` playbooks (Task 5.2) and `conjure-prototypes.md` (plan 4).
- `skills/cross-research/SKILL.md` and `agents/cross-research-chef/AGENT.md`.
- Per-type search methods and section shapes (Task 5.2).

## Permissions
- Inherited from plan 5.



## Final State
Both scope playbooks exist with the sections `## When To Use`, `## Steps`, `## Output Shape` and `## Checks`. Following one, the Research Agent researches a part through one researcher sub-agent per Output Type and a fresh Link Checker, and returns a part that meets every shared rule in plan 5's `final verification`. The two files differ only in the part ending, the source counts and the word caps.

### Final Verification
- Both files are non-empty and have exactly the 4 sections, in order.
- Every shared rule appears in both files, worded identically: the Finding format, the source bar and independence, source kinds and order, dates and `⚠ stale`, confidence, the three exact notice strings, `from brief` citations, the TL;DR, the Link Checker, the sub-agent inputs (never the raw `Context:`), the "no reliable source" search minimum, word counting and trimming.
- `scope-narrow.md` alone has: the ending "What this means for your decision", 3–6 distinct sources, ≤ 400 words per section. `scope-broad.md` alone has: the ending "Map of the field" (camps, key sources, open debates), 8–15 distinct sources, ≤ 900 words per section.
- Broad findings passed to a narrow part are cited as `Part <n>·F<k>`. They are not researched or link-checked again, and they count toward the narrow part's 3–6 distinct sources.
- When the Link Checker drops Findings, the part ends with one line, `Link Checker dropped <n> finding(s): <reasons>`. The line is not counted in the caps and is absent when nothing was dropped.
- Over the cap, lowest-confidence Findings are cut first, then the longest "why" lines are shortened. A Finding that a recommendation or decision line rests on is never cut.
- Each part has its own TL;DR and ending, and there is no overall TL;DR. For an agent caller, `Assumptions` stays the last section.
- Behaviour: plan 5's Evidence run (examples 1, 3, 4 and 5 narrow; example 2 broad) passes every shared rule in plan 5's `final verification`.
- **Demo** `plan/plan-5/task-1-demos/01-narrow-vs-broad.html` (+ `.spec.md`): a two-part report (broad, then narrow) showing the broad→narrow handoff `Part 1·F2`, the Link Checker line, and which lines differ between the two scope files. Made with `interactive-prototype`.
- Plan demos `plan/plan-5/demos/01-sample-reports.html` and `02-research-flow.html` show the target behaviour.



## Current Delta
- `scope-narrow.md` and `scope-broad.md` are 0 bytes.
- The plan-1 guard `test/plan_1/test_plan_level.py:36-49` fails once they are written (altered by the Verification Handler, not by this Task).



## How 
- Shared rules are worded identically in both files (ADR 0009). No shared rule appears in any `conjure-*.md`.
- `## Steps` starts one researcher sub-agent per Output Type in the part (`general-purpose`, the Research Agent's model), passing only the part's question, Output Type, scope and the text of `conjure-<type>.md`. It then starts one fresh Link Checker that gets only the claims and their links.
- Researchers use `WebSearch` (standard first, extended when results are thin, niche or recent) and `WebFetch`, never `deep-research`.
- "No reliable source found" only after ≥ 3 differently worded searches plus 1 extended-mode search.
- The Research Agent counts words per section and trims to the cap before returning.
- "Fast-moving topic" means software, AI/ML, web or security.

### How out of scope
- Search targets per Output Type (Task 5.2).



## Context
- [examples] Plan 5's 5 example requests: 1, 3, 4 and 5 are narrow and 2 is broad.




## Other Specs
- `plan/plan-5/demos/01-sample-reports.spec.md` → Rules (format, notices, source counts).
- `plan/plan-5/demos/02-research-flow.spec.md` → Behaviors (the 8 outcomes of one point).
