# Sub-plan: Bugs fixed the pstack way, each as a PR

**plan-id:** 46  ·  **task-id:** 46.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 46.1


## Goal
`/cross-mode` fixes bugs the pstack way and ends each finished job in one Job PR: reproduce on the real surface, find the cause with evidence, a failing test before the fix, a fresh checker and the PR Review, then the PR with the cause and the proof. A second bug found on the way gets its own PR. It reads `/cross-critique` tickets on GitHub or in `critique/` and closes them by their PR. Its helper is the new `cross-mode-chef`, which can't merge, and it catches up on its open Job PRs before each request.

## Why
- **Why the user wants this:** "I really like how P stack handles bug bugs and documenting bug bugs and fixing bugs" ([Where does /cross-mode send each request?](https://github.com/rosscarmen71/cross-stack/issues/54)).
- **Why this result:** bug fixing "copies pstack as closely as possible: when the bug won't show itself, when it finds another bug, when it gets stuck, and for what is in the PR". "Jobs that `/cross-mode` does itself end in a PR, bug fixes included." A critique ticket "is treated like any other request" (ticket 54). Only the user merges (ticket 70).
- **Why this approach:** bugs come first because they set up everything later jobs reuse: the Job PR path (`opening-a-pr.md`), the checker, the helper, the catch-up and the special parts of every kind. A helper that carries the merge guard keeps "only the user merges" true without trusting its brief.

## Out of scope
- Changes, new things, slow things and tidying as their own playbooks (Task 46.3).
- Repairing a broken test and `/correct`'s PRs (Task 46.4); this Task only points to `broken-test.md`.
- What a Job PR does after it opens (plan 43).
- `/cross-critique` and `/cross-design` themselves.
- The pstack plugin.

## Permissions
- The plan's Permissions.


## Final State
`playbooks/bug-fix.md`, `playbooks/opening-a-pr.md` and `playbooks/critique-ticket.md` exist; `SKILL.md` has the catch-up, the bug and ticket rows, `## Helpers` and `## Its Job PR`; `cross-mode-chef` exists and `guard-main.py` stops it merging; `cross-judge-chef` can check a `/cross-mode` job; `job-pr` allows a stacked bug found on the way.

### Final Verification
- `plan/plan-46/task-2-demos/01-bugs-as-prs.spec.md`: every file this Task writes, and ten behaviors from live runs. Made with the spec playbook. Its rules 1 to 11 and its examples are each a requirement.
- The path "a bug" and the three critique-ticket paths of `plan/plan-46/demos/03-jobs-it-does-itself.spec.md` (💡 and 🏗️ only as far as routing to the matching row or opening `/cross-design`).
- The "Bug you reported", "Bug found on the way" and "Critique ticket" kinds of `plan/plan-46/demos/04-its-prs.spec.md`.
- **Practice runs** (runs 1 and 5 of the plan, and part of run 4): `recipe-box` in the sandbox with two planted bugs; a ❌ sub-issue made in `/cross-critique`'s layout, then a closed one; a copy with no remote and a `critique/01-recipe-box/` folder; a second copy where the scripted user says "stop for today" halfway, then "carry on" in a new chat. A fresh judge reads every transcript and the sandbox's state; two judges on different models score the PRs against demo 04's spec.
- Must-haves 2, 3, 4 and 6 of the plan, for these runs.


## Current Delta
- No bug playbook, no PR step, no helper, no checker brief and no catch-up in `/cross-mode`.
- poteto-mode's `bug-fix.md` (15 lines) and `opening-a-pr.md` (34 lines) are only in the pstack plugin and name `poteto-agent`, `control-ui`, `control-cli`, `deslop`, `why`, Cursor's `/loop`, Origin and Graphite.
- `guard-main.py` (plan 38, extended by plan 43) names four agents; `agents/` has no `/cross-mode` helper; `cross-judge-chef` has no brief for checking a job without a plan beyond plan 43's PR Review.
- `skills/job-pr/SKILL.md` (plan 43) starts every Job Branch from main.
- Nothing reads `/cross-critique` tickets to fix them.


## How 
- Copy poteto-mode 0.15.36's `bug-fix.md` and `opening-a-pr.md` line for line, changing only what the spec's rules 2 and 3 list.
- `principle-use-helpers-on-purpose` at every former "delegate" line, `principle-maker-never-has-the-last-word` at the checker and the failed fix, `principle-shaping-or-settled-work` at the design step, each in brackets at the end of its sentence.
- The fixture repo of plans 38 and 43 (bare `origin`, fake `gh` on `PATH`) gains cases for `cross-mode-chef` under `guard-main.py`.
- A Check compares `bug-fix.md` and the kept parts of `opening-a-pr.md` with pstack 0.15.36, allowing only the listed changes.
- Must-have 8 of the plan.

### How out of scope
- A new hook for test files (the checker's diff check covers it, plan Context).
- Any change to `job-pr` beyond the one line of rule 5.



## Context
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] Plan: /cross-critique: https://github.com/rosscarmen71/cross-stack/issues/93
- [map] Plan: PRs without a plan: https://github.com/rosscarmen71/cross-stack/issues/94
- [auto-yes] 🟡 `cross-mode-chef` in place of `poteto-agent`; `verify-<app>` or driving it directly in place of the control skills; a tidy step plus `no-comments` in place of `deslop`.
- [auto-yes] 🟡 A bug found on the way that needs the first fix is stacked on it, with "Merge #<n> first".
- [auto-yes] The checker is a fresh `cross-judge-chef`; the test rule is kept by its diff check.
- [auto-yes] A closed ticket gets one line and nothing else; a private security problem is fixed without describing how to use it, and asked about before pushing.



## Other Specs
- `plan/plan-46/task-2-demos/01-bugs-as-prs.spec.md`
- `plan/plan-46/demos/01-a-day-with-cross-mode.spec.md` rules 12 to 16
- `plan/plan-46/demos/03-jobs-it-does-itself.spec.md`
- `plan/plan-46/demos/04-its-prs.spec.md`
