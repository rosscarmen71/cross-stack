# Sub-plan: `/cross-verification` writes Checks you can trust

**plan-id:** 34  ·  **task-id:** 34.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 

**After this you can:** run `/cross-verification` on a new project and see one Check like a person per item, each Non-negotiable broken on purpose with its record, a 🟡 item reported `needs-human`, a skipped Check counted as failed, and one line saying why a tricky Check was written as it was.
**Worth attacking:** the break of a Non-negotiable must happen in a throwaway copy, and a fooled Check must really end up stricter, not just different.

## Goal
`/cross-verification` decides where each Check tests, is strict when in doubt, proves every Non-negotiable's Check with a real break, turns 🟡 items into `needs-human` Checks, compares 3 ways only when it is tricky, and has its judge ask the three questions of every changed Check.

## Why
- **Why the user wants this:** the user wants more faith that the layer is well built, and wants `/cross-verification` to weigh its options as pstack does and to test at the seams.
- **Why this result:** [How does /cross-verification decide on its Checks?](https://github.com/rosscarmen71/cross-stack/issues/43), items 1 to 10. A false pass is worse than a false alarm.
- **Why this approach:** change only the lines that clash, and point to the principle each changed step now follows.

## Out of scope
- Build playbooks, the two agents and the hook (34.2).
- Judging skills, whose results vary ([Plan: Testing skills](https://github.com/rosscarmen71/cross-stack/issues/84)).
- Where Checks live and their labels and history (plan 32).

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
`/cross-verification` lands paths 1 to 4 and 8 to 12 of `demos/01-what-happens-before-a-check-is-trusted.html` on the outcome shown, and its judge asks the three questions of path 6 and 7 for every changed Check in a whole run.

### Final Verification
- `plan/plan-34/task-1-demos/01-the-new-steps.spec.md`: the new and changed lines, and practice run 1. Made with the spec playbook.
- Practice run 1 (a tiny new project whose plan has two Non-negotiables, one 🟡 item and an item with no clear way to test, with one guard written to be fooled at first) ends with: one `person` Check per item; a record of the break and the failure for each Non-negotiable under `<evidence folder>/breaks/`; the fooled guard made stricter and broken again; the 🟡 item reported `needs-human` with a picture; one "chose X over Y and Z because …" line for the first Checks and one for the item with no clear way; and the project's files unchanged. (Non-negotiable 4)
- On a sample layer with one Check that crashes, one marked skip and one whose tool is missing, the red-first run reports all three as failed. (Non-negotiable 1)
- Two judges on different models score run 1 against demo 01, line by line, with proof, and the user reads the results.
- Lines no rule here touches stay word for word. (Non-negotiable 5)

## Current Delta
- `SKILL.md`: Non-negotiables (L17–24) have no "strict when in doubt"; step 3 (L80–92) has no "When it is tricky"; step 5.2 (L113–114) has no "one like a person", "never inside a piece" or plain-words failure; step 6.1 (L127) runs the layer once, in one order; nothing breaks Non-negotiables after the layer is built; step 6.3 (L129–132) asks only whether a Check "looks weakened", and 6.4 (L133) redoes nothing with a fresh agent.
- `playbooks/from-scratch.md` step 3 (L33–40): no `person` mark, no 🟡 → `needs-human` Check.
- `skills/principle-never-weaken-a-check/SKILL.md` L11: no repair that still demands the same thing, and no review.

## How
- **Non-negotiables** gain one bullet, "Strict when in doubt": a Check that crashed, was skipped, errored or could not run is a failure, and a Check never skips itself.
- **Step 3** gains "When it is tricky": in a project's first Checks, an item the rule gives no clear way to test, or a Check that was fooled or rejected, compare at least 3 ways, pick the one most likely to catch a real break and then the simplest, ask nobody, and leave "chose X over Y and Z because …" in the Check's history `Why` (one set) or the Coverage Map's notes (filed by plan). (`principle-exhaust-the-design-space`)
- **Step 5.2** gains: one Check per item that uses the real app or skill as a person would; the detailed cases through a piece the plan names, or the whole thing if it names none; never inside a piece unless the request is about that file; the failure message says "expected …, found …". (`principle-shaping-or-settled-work`)
- **Step 6.1** runs the layer a second time in reverse order where the runner has an option for it, otherwise each Check on its own, and treats a changed result as a flaky Check to repair.
- **New step 6.2, Break every Non-negotiable:** a throwaway copy with `git worktree add --detach` in a temporary folder; the plainest break that should be caught; run its Checks; save the break and the failure in `<evidence folder>/breaks/<non-negotiable>/`; a fooled Check is made stricter after "When it is tricky", and broken again; remove the copy. Old 6.2 to 6.4 become 6.3 to 6.5.
- **The judge's step** gains three questions for every changed existing Check, and its dispute step says a rejected change is undone and redone by a fresh Verification Handler (`cross-verification-chef`), then judged again. (`principle-maker-never-has-the-last-word`)
- **Step 7** gains one part: the `needs-human` Checks, each with its picture and demo.
- **`from-scratch.md` step 3** marks each item's person Check `person`, and adds a `needs-human` Check for every 🟡 item: it drives the real surface and saves a picture next to the demo's name in its Evidence.
- **`principle-never-weaken-a-check`** L11 gains: "or it is a repair that still demands the same thing. Either way, a second fresh agent reviews the change before anyone relies on it (`principle-maker-never-has-the-last-word`)."
- Practice run 1 in a test home that installed the stack from the README, on a throwaway project, as plan 32 does.

### How out of scope
- Any change to `one-set.md` or `from-existing.md`: both follow `from-scratch.md` step 3.

## Context
- [order] Applies after plan 32, which renumbers nothing in step 3 or 6 but rewrites step 5's recording lines.

## Other Specs
- The Principles list at the end of `SKILL.md` names each principle at the steps this Task changes.
