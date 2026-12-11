# Sub-plan: Changes, new things, slow things and tidying, each as a PR

**plan-id:** 46  ·  **task-id:** 46.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 46.2


## Goal
`/cross-mode` does changes, new things, slow things and tidy-ups itself, the pstack way, each as one Job PR: a small change stays small, a real question is asked once and small choices are listed, a design choice others depend on goes to `/cross-design`'s agent playbook, a speed-up shows one number before and after, and a tidy-up proves nothing changed. 💡 and 🏗️ critique tickets reach these jobs through Task 46.2's routing.

## Why
- **Why the user wants this:** inherited from the plan. The user said "just do it" to all four examples: a green button, sorting by name, a favorites button, and letting people share recipes ([Where does /cross-mode send each request?](https://github.com/rosscarmen71/cross-stack/issues/54)).
- **Why this result:** "It makes the small choices itself and tells the user, such as where a favorites button goes. It asks when a wrong guess would mean building the wrong thing, such as who can see a shared recipe." "'Make the Save button green' never turns into a big ceremony" (ticket 54). For small requests, "if pieces have to be arranged, it compares designs itself, picks one and says why. It shows the design first only if the user asks for that" ([Grill: Which steps follow deep modules, and which less is more?](https://github.com/rosscarmen71/cross-stack/issues/62)).
- **Why this approach:** the three playbooks are poteto-mode's, with the map's decisions swapped in: expensive skills as guidance (ticket 61), the design step only for Shaping Work, and `/cross-design`'s agent playbook in place of a bare `architect`.

## Out of scope
- Bugs, critique-ticket reading and the Job PR path (Task 46.2).
- Broken tests and `/correct` (Task 46.4); this Task only points to `broken-test.md`.
- Hillclimb, prototype, visual parity and the other long jobs (ticket 97).
- The pstack plugin.

## Permissions
- The plan's Permissions.


## Final State
`playbooks/feature.md`, `playbooks/perf-issue.md` and `playbooks/refactoring.md` exist; `SKILL.md`'s routing table has their three rows; `ADAPTED.md` has their rows.

### Final Verification
- `plan/plan-46/task-3-demos/01-changes-slow-and-tidy.spec.md`: every file this Task writes, and nine behaviors from live runs. Made with the spec playbook. Its rules 1 to 6 and its examples are each a requirement.
- The paths "a change or something new" (all three), "something slow", "something messy", "💡 could be better" and "🏗️ badly designed" of `plan/plan-46/demos/03-jobs-it-does-itself.spec.md`.
- The kinds "Small change", "Something new", "Slow thing", "Tidying" and "A skill" of `plan/plan-46/demos/04-its-prs.spec.md`.
- **Practice runs** (runs 2 and 3 of the plan, and the 💡 and 🏗️ part of run 4), plus one run where the scripted user asks to change one line of a sample skill's steps in a skills repo copy, to show the "A skill" kind. A fresh judge reads every transcript; two judges on different models score the PRs against demo 04's spec.
- Must-haves 3, 4, 5 and 6 of the plan, for these runs.


## Current Delta
- No feature, perf or refactoring playbook in `/cross-mode`; requests for them go to `figure-it-out` after Task 46.2.
- poteto-mode's `feature.md` (21 lines), `perf-issue.md` (25) and `refactoring.md` (16) are only in the pstack plugin; `feature.md` step 4 makes `arena` mandatory, and all three delegate to a Grok model through `poteto-agent` and prove work with Cursor's control skills.


## How 
- Copy the three poteto-mode playbooks line for line and change only what the spec's rules 2 to 4 list.
- `principle-shaping-or-settled-work` at each design step, `principle-use-helpers-on-purpose` at each former "delegate" line.
- A Check compares each playbook with pstack 0.15.36, allowing only the listed changes.
- Must-have 8 of the plan.

### How out of scope
- Any change to `when-an-agent-asks.md`, `architect` or `arena`.



## Context
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] Grill: Which steps follow deep modules, and which less is more?: https://github.com/rosscarmen71/cross-stack/issues/62
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [map] Plan: /cross-design: https://github.com/rosscarmen71/cross-stack/issues/77
- [auto-yes] `arena` named as guidance, not mandatory (ticket 61).
- [auto-yes] A design choice in a job goes to `/cross-design`'s agent playbook, not the door.
- [auto-yes] A slow thing's PR type is `fix`.



## Other Specs
- `plan/plan-46/task-3-demos/01-changes-slow-and-tidy.spec.md`
- `plan/plan-46/demos/03-jobs-it-does-itself.spec.md`
- `plan/plan-46/demos/04-its-prs.spec.md`
