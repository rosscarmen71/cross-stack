# Sub-plan: A PR you can read in a minute

**plan-id:** 36  ·  **task-id:** 36.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 

**After this you can:** read the PR template, and hand the PR Review a bad and a good description and see the bad one sent back with the broken rule and the good one pass.
**Worth attacking:** the five never-OK rules are judged by reading, so a lenient reviewer would let every later PR through.

## Goal
One template says what every PR made while building a plan looks like: the title, the parts of a Task PR, a fix PR and the Plan PR, and the five things that are never OK. A fresh judge can review a PR against it, and every Task's own verdict carries the plain-words list of what is tested.

## Why
- **Why the user wants this:** the user decides from the description and the pictures, and opens the code only if something seems off ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)).
- **Why this result:** rules 8 to 15 and 19 of `demos/01-prs-you-can-review.spec.md`. The maker of a PR never has the last word on it ([When does work split between agents?](https://github.com/rosscarmen71/cross-stack/issues/40)).
- **Why this approach:** one template is read by every agent that writes a PR, and by later plans that make PRs without a plan. The builder never sees a Check, so the judge who ran them writes the Tests part.

## Out of scope
- Who opens a PR and when (36.2), the Plan PR's opening and the words (36.3).
- Changing what the judge checks in the code.

## Permissions
- Old Checks that freeze the text of a skill, agent, playbook or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

## Final State
`skills/cross-execute/templates/pr.md` holds rules 8, 10, 11, 12, 13, 15 and 19 with examples. `opening-a-pr.md` follows it. The judge has "Reviewing A PR" (rule 9), and the Verdict Format has the `Tests in plain words` block (rule 14).

### Final Verification
- `plan/plan-36/task-1-demos/01-the-template-and-the-review.spec.md`: every rule and the review's sample PRs. Made with the spec playbook.
- Rules 8 to 15 and 19 of `demos/01-prs-you-can-review.spec.md`, as the template and the judge state them.
- Given the six prepared PRs in `test/fixtures/plan-36/review/`, a fresh judge following "Reviewing A PR" sends back the five broken ones naming the right rule, and says `ok` to the last. (Must-have 5)
- `opening-a-pr.md` no longer names `## Scope`, `## Tradeoffs`, `## Blast Radius` or `## Verification`, or "under 40 lines".

## Current Delta
- `skills/cross-execute/templates/` does not exist.
- `opening-a-pr.md` L9–11: today's title and six parts.
- `agents/cross-judge-chef/AGENT.md`: no PR review. `handle-verification.md` Verdict Format (L30–39): no plain-words list of tests.

## How
- `templates/pr.md` has a short intro, then `## Title`, `## Task PR`, `## Fix PR`, `## Plan PR` and `## Never OK`, each Markdown block filled with the calendar example of the demo slides.
- `opening-a-pr.md` keeps its push and open steps, points to the template for the title and body, and adds: open with `gh pr create --title … --body-file …`, never as a draft; update with `gh pr edit --body-file …`; run the PR Review first and after every change.
- "Reviewing A PR" in the judge, like plan 34's "Reviewing a changed Check": if the brief asks for a PR review, read the description, the diff against the base (`git diff <base>...<branch>`), the Sub-plan or plan and the demos, apply the five rules, and reply only in rule 9's format. Rule 2, "something not asked for", compares the diff and the description with the Sub-plan's goal, scope and `How`.
- The Verdict Format gains the `Tests in plain words` block, filled only at a Task's own verification and at the final verification, and `none` elsewhere.

### How out of scope
- Any change to the judge's steps 1 to 11 other than filling the new block.

## Context
- [order] First Task. 36.2 and 36.3 use the template.

## Other Specs
- The six prepared PRs: `unclear-in-a-minute`, `not-asked-for` (adds a dark mode nobody asked for), `no-proof` ("now works", no screenshot or output), `no-before-after`, `jargon` ("added EventColorProvider to the DI container"), and `good`.
