# Sub-plan: Your tests in every PR and after every build

**plan-id:** 39  ·  **task-id:** 39.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 39.2


## Goal
The judge adds a Layer Snapshot to its verdict at every Task's own verification and at the final verification, every Task PR carries it under the Tests part, the Plan PR carries the whole plan's in `## Checked together`, and a finished build's last message links the full page. After this Task the user can build a sample plan and see all three.

## Why
- **Why the user wants this:** inherited from the plan, and goal 5's "with a snapshot in every PR".
- **Why this result:** 🟡 what the smaller picture shows was open, and decided here on the user's yes in advance: how all the tests stand by part, and the problems the PR did not cause, because the Tests part already says, in words, what this Task tests ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)). Nothing is folded.
- **Why this approach:** the judge makes it, like plan 36's Tests block, because the builder never sees a Check.

## Out of scope
- The PR's other parts, its title and the PR Review (plan 36).
- PRs made without a plan.
- The page itself (39.2) and the Run Record (39.1).

## Permissions
- Inherited from the plan.


## Final State
`show-layer --snapshot --since <verdict>` prints the snapshot of demo 03. `cross-judge-chef` runs the layer through the Layer File's `Run all` and adds the `Layer Snapshot` block to its verdict at a Task's own verification and at the final verification, the Verdict Format shows it, `templates/pr.md` places it, and `/cross-execute`'s wrap-up builds the page and ends its report with the link. The README and two guides say how to see your tests.

### Final Verification
- `plan/plan-39/demos/03-the-smaller-picture.html` (+ `.spec.md`): every behavior, rule and example holds in practice run 1's PRs on GitHub.
- `plan/plan-39/task-3-demos/01-the-end-of-a-build.html` (+ `.spec.md`): the last message of a finished build, with its link, and the page it opens. Made with the interactive-prototype playbook.
- `agents/cross-judge-chef/AGENT.md` says to run the whole layer with the Layer File's `Run all` and to add `Layer Snapshot` at a Task's own verification and at the final verification, and nowhere else.
- The Verdict Format in `handle-verification.md` has a `- **Layer Snapshot:**` block after `Tests in plain words`.
- `skills/cross-execute/templates/pr.md`'s Task PR `## Tests` and Plan PR `## Checked together` say to copy the `Layer Snapshot` block word for word under the `Tests in plain words` block.
- `/cross-execute`'s step 4 report ends with `See all your tests: <path>`.
- `README.md`, `docs/plan-files.md` and `docs/skill-catalogue.md` say how to see your tests, and show the verdict's new block.
- **Non-negotiable 4** of the plan, in practice run 1.

## Current Delta
- The judge runs `python3 -m unittest discover -s test -t .` and writes no snapshot. The Verdict Format has no `Layer Snapshot`.
- Plan 36's `templates/pr.md` has the judge's `Tests in plain words` block only, in `## Tests` and `## Checked together`.
- The step 4 report of `/cross-execute` has no link to the tests.

## How 
- The plan's How items on the snapshot and on the link after a build apply.
- `--since` reads the Baseline verdict's `Layer Snapshot` for per-part counts and its `Checks` lines for which things were already not passing.
- The judge writes the block only when its whole-layer run left a Run Record. Otherwise it writes `Layer Snapshot: none, the layer has no runner yet`, and the PR's `## Tests` says the same in one line.

### How out of scope
- Images of the page in PRs. The snapshot is Markdown only.

## Context
- [map] Plan: The picture of your tests: https://github.com/rosscarmen71/cross-stack/issues/92
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [auto-yes] What the smaller picture shows: option A of `demos/sketch-01-what-the-smaller-picture-shows.html` 🟡 (see the plan's context).
- [auto-yes] Where it goes: inside `## Tests` and `## Checked together`, no tenth part 🟡 (see the plan's context).

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- `plan/plan-36/demos/01-prs-you-can-review.spec.md` rules 11, 14 and 19: the parts this snapshot sits in.
