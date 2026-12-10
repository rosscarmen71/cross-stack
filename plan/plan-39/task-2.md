# Sub-plan: See all your tests on one page

**plan-id:** 39  ·  **task-id:** 39.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 39.1


## Goal
Saying "show me my tests" in any chat, or running `tools/show-layer`, opens the Layer View of the project: what needs you on top, the map of the parts, the table, each part's list and a card for every thing, with the four signs, the plan filter and the warning when files changed since the run. After this Task the user can open this project's real page.

## Why
- **Why the user wants this:** inherited from the plan: to see at a glance what passes and fails, part by part, and what the layer is made of.
- **Why this result:** [What does the picture of the layer look like?](https://github.com/rosscarmen71/cross-stack/issues/42): four signs, problems first, opened only when asked. 🟡 The first screen and the card are unsure yeses, so the build ends with the user looking at them in this project's real page.
- **Why this approach:** a file rebuilt on request, with no server, so looking never runs or changes anything; a part skill so plain words open it in any chat.

## Out of scope
- The Layer Snapshot, the judge and the link after a build (39.3).
- The Run Record and the map tables (39.1).
- Any button that runs tests or changes the project.

## Permissions
- Inherited from the plan.


## Final State
`skills/cross-verification/tools/show-layer` builds `<evidence folder>/layer-view.html` from the Layer File, the Coverage Maps and the latest Run Record, and opens it. `tools/show-layer` starts it from the stack's root. The `show-tests` part skill opens it when the user asks in plain words, and is listed as a part. In this project the page shows the real Checks as demo 01 does.

### Final Verification
- `plan/plan-39/demos/01-the-layer-view.html` (+ `.spec.md`) and `plan/plan-39/demos/02-one-things-card.html` (+ `.spec.md`): every behavior, rule and example holds for the real page, in headless Chrome. The demo controls are not part of the real page.
- `plan/plan-39/demos/04-which-sign.html` (+ `.spec.md`): every path lands on its sign on the real page, using the sample layers of 39.1.
- `plan/plan-39/task-2-demos/01-asking-for-the-page.html` (+ `.spec.md`): the four answers in chat when the user asks for the page (a page, no Run Record yet, filed by plan, no layer). Made with the interactive-prototype playbook.
- `show-layer` on a sample layer of 2,000 approved things writes the page in under 2 seconds, and the page's first screen is drawn in under 2 seconds in headless Chrome on this Mac.
- `rules/cross-doors.md` lists `show-tests` among the parts, and `test_doors` passes.
- `.claude/skills/verify-cross-skills/SKILL.md` has a section on driving the Layer View.
- **Non-negotiables 1, 2, 3 and 5** of the plan, on the real page.
- 🟡 The first screen and the card in this project's real page are `needs-human`: the user looks at them and says yes, or says what to change.

## Current Delta
- No `show-layer`, no `layer-view.html`, no `tools/show-layer`, no `show-tests` skill.
- `rules/cross-doors.md` lists no part for seeing the tests.
- `verify-cross-skills` covers the Plan View and the docs drawings only.

## How 
- The plan's How items on the page and on opening when asked apply.
- `layer-view.html` starts from demo 01's prototype, without its demo controls, with the data block filled by `show-layer`. `show-layer` turns each Run Record entry into a sign as `04-which-sign.spec.md` says, groups problems as demo 01's spec says, and computes "files changed since" by comparing the Run Record's `commit` and `fingerprint` with now.
- `show-layer` exits 0 with the page's path on its last line, 2 with one plain-words line when there is no one-set layer, and 3 with one line when the project is filed by plan.
- `show-tests` stays under 40 lines: when to use it, the one command, the one-line answer, and the three cases with no page.

### How out of scope
- A server or live updates. The page is rebuilt when asked again.

## Context
- [map] Plan: The picture of your tests: https://github.com/rosscarmen71/cross-stack/issues/92
- [map] What does the picture of the layer look like?: https://github.com/rosscarmen71/cross-stack/issues/42
- [auto-yes] First screen: problems, then the map, then the table (Version A) 🟡 (see the plan's context).
- [auto-yes] The card as agreed, with "More" holding the history and the technical details 🟡 (see the plan's context).
- [auto-yes] How the user asks: a part skill `show-tests`, plus `tools/show-layer` 🟡 (see the plan's context).

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- `plan/plan-39/demos/05-the-run-record.spec.md`: what the page reads.
