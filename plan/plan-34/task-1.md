# Sub-plan: `/cross-verification` writes Checks you can trust

**plan-id:** 34  ·  **task-id:** 34.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 

**After this you can:** run `/cross-verification` on a new project and see one Check like a person per item, a 🟡 item reported `needs-human`, a skipped Check called red for the wrong reason, and one line saying why a tricky Check was written as it was.
**Worth attacking:** a crash, a skip or a missing tool must never be read as red for the right reason, and no Check may reach inside a piece the request is not about.

## Goal
`/cross-verification` decides where each Check tests, is strict when in doubt, turns 🟡 items into `needs-human` Checks, compares 3 ways only when it is tricky, and has its judge ask the three questions of every changed Check.

## Why
- **Why the user wants this:** the user wants more faith that the layer is well built, and wants `/cross-verification` to weigh its options as pstack does and to test at the seams.
- **Why this result:** [How does /cross-verification decide on its Checks?](https://github.com/rosscarmen71/cross-stack/issues/43), items 1 to 10. A false pass is worse than a false alarm.
- **Why this approach:** change only the lines that clash, and point to the principle each changed step now follows.

## Out of scope
- Build playbooks, the two agents, the hook, and breaking Non-negotiables once the code is built (34.2).
- Judging skills, whose results vary ([Plan: Testing skills](https://github.com/rosscarmen71/cross-stack/issues/84)).
- Where Checks live and their labels and history (plan 32).

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
`/cross-verification` lands paths 1, 2 and 8 to 12 of `demos/01-what-happens-before-a-check-is-trusted.html` on the outcome shown, keeps breaking each guard Check once when it is written, and its judge asks the three questions of paths 6 and 7 for every changed Check in a whole run. The repair rule reads the same in the principle, `from-existing.md` and the skill catalogue.

### Final Verification
- `plan/plan-34/task-1-demos/01-the-new-steps.spec.md`: the new and changed lines, and practice run 1. Made with the spec playbook.
- Practice run 1 (a tiny new project whose plan has two Non-negotiables, one 🟡 item and an item with no clear way to test, and a sample Check marked skip) ends with: one `person` Check per item; no Check that reads or imports a file inside a piece; the skipped Check called `red for the wrong reason` and fixed before the judge; the 🟡 item reported `needs-human` with a picture; one "chose X over Y and Z because …" line for the first Checks and one for the item with no clear way; and the user's real setup and projects unchanged. (Non-negotiable 6)
- On a sample layer with one Check that crashes, one marked skip and one whose tool is missing, the red-first run calls all three `red for the wrong reason`, the third with what is missing. (Non-negotiable 1)
- `principle-never-weaken-a-check`, `from-existing.md` and `docs/skill-catalogue.md` all allow a repair that still demands the same thing, once a second fresh agent has said yes, and none of them still says a Check may change only when the plan changed the behavior.
- Two judges on different models score run 1 against demo 01, line by line, with proof, and the user reads the results.
- Lines no rule here touches stay word for word. (Non-negotiable 5)

## Current Delta
- `SKILL.md`: Non-negotiables (L17–24) have no "strict when in doubt"; step 3 (L80–92) has no "When it is tricky"; step 5.2 (L113–114) has no "one like a person" or plain-words failure, and allows an internal file path "unless there is no other way"; the red-first run does not say a crash, a skip or a missing tool is red for the wrong reason; step 6.1 (L127) runs the layer once, in one order; step 6.3 (L129–132) asks only whether a Check "looks weakened", and 6.4 (L133) redoes nothing with a fresh agent.
- `playbooks/from-scratch.md` step 3 (L33–40): no `person` mark, no 🟡 → `needs-human` Check.
- `skills/principle-never-weaken-a-check/SKILL.md` L3 and L11, `playbooks/from-existing.md` L44 and `docs/skill-catalogue.md` L44: a Check may change only when the plan changed the behavior, which also blocks a repair of a flaky Check, and nothing asks for a review.

## How
- **Non-negotiables** gain one bullet, "Strict when in doubt": in the red-first run, a Check that crashed, was skipped, errored or could not run is `red for the wrong reason` and is fixed before the judge; a Check never skips itself, and a missing tool makes it fail with what is missing.
- **Step 3** gains "When it is tricky": in a project's first Checks, an item the rule gives no clear way to test, or a Check that was fooled or rejected, compare at least 3 ways, pick the one most likely to catch a real break and then the simplest, ask nobody, and leave "chose X over Y and Z because …" in the Check's history `Why` (one-set project) or in a comment at the top of the Check itself (project filed by plan, whose Coverage Map has no place for it). (`principle-exhaust-the-design-space`)
- **Step 5.2** gains: one Check per item that uses the real app or skill as a person would; the detailed cases through a piece the plan names, or the whole thing if it names none; never inside a piece unless the request is about that file, which replaces "unless there is no other way"; the failure message says "expected …, found …". (`principle-shaping-or-settled-work`)
- **Step 6.1** runs the layer a second time in reverse order where the runner has an option for it, otherwise each Check on its own, and treats a changed result as a flaky Check to repair.
- **No new step, and no renumbering.** Breaking a Non-negotiable once the code is built is 34.2's. Step 5.4's guard-Check break, when the Check is written, stays as it is.
- **The judge's step (6.3)** gains three questions for every changed existing Check, and its dispute step says a rejected change is undone and redone by a fresh Verification Handler (`cross-verification-chef`), then judged again; for the third question it runs the old and the new version against the same broken throwaway copies. (`principle-maker-never-has-the-last-word`)
- **Step 7** gains one part: the `needs-human` Checks, each with its picture and demo.
- **`from-scratch.md` step 3** marks each item's person Check `person`, and adds a `needs-human` Check for every 🟡 item: it drives the real surface and saves a picture next to the demo's name in its Evidence.
- **`principle-never-weaken-a-check`** L3 and L11 gain: "or it is a repair that still demands the same thing. Either way, a second fresh agent reviews the change before anyone relies on it (`principle-maker-never-has-the-last-word`)." `from-existing.md` L44 and `docs/skill-catalogue.md` L44 say the same in their own words.
- Practice run 1 in a test home that installed the stack from the README, on a throwaway project, as plan 32 does.

### How out of scope
- Any change to `one-set.md`, and any change to `from-existing.md` beyond L44: both follow `from-scratch.md` step 3.

## Context
- [order] Applies after plan 32, which renumbers nothing in step 3 or 6 but rewrites step 5's recording lines.

## Other Specs
- The Principles list at the end of `SKILL.md` names each principle at the steps this Task changes.
