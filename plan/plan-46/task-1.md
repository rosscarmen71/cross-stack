# Sub-plan: The front door

**plan-id:** 46  ·  **task-id:** 46.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 


## Goal
`/cross-mode` gets its body: what it is, how it starts, the user's always-on rules, pstack's other working rules, and the routing table for questions and doors. A question about the project is answered with a picture and changes nothing; finding problems, a design question, versions to try and an approved plan open their door straight away; research waits; a plan or a map is never opened or offered; anything else goes to `figure-it-out`. The ten empty playbooks are deleted.

## Why
- **Why the user wants this:** inherited from the plan: one "everything interface" for their own skills, in their "in-depth way" ([Where does /cross-mode send each request?](https://github.com/rosscarmen71/cross-stack/issues/54)).
- **Why this result:** "It says what it understood, then starts straight away. It asks first only if the request could mean two really different things." "The cross mode skill never ever calls the cross plan skill." A question "answers in the chat, and changes nothing" (ticket 54). The user's own rule: plain words, and a picture whenever it explains something.
- **Why this approach:** this Task lays down the parts every later Task builds on (the start, the rules, the table), and copies poteto-mode's text so pstack's way of working comes along whole. The front door comes first because it can be tried without any PR: a question, a door and a refusal of a plan.

## Out of scope
- Jobs that change the project, the Job PR, helpers, the catch-up (Tasks 46.2 to 46.4).
- Changes to the doors themselves, or to `rules/cross-doors.md`.
- The long-job abilities (ticket 97).
- The pstack plugin.

## Permissions
- The plan's Permissions.
- The ten empty files in `skills/cross-mode/playbooks/` may be deleted.


## Final State
`skills/cross-mode/SKILL.md` has its nine sections; `skills/cross-mode/playbooks/` holds only `investigation.md`; questions, doors, research and plan requests behave as `task-1-demos/01-the-front-door.spec.md` says; `ADAPTED.md` and the three guides say what `/cross-mode` is.

### Final Verification
- `plan/plan-46/task-1-demos/01-the-front-door.spec.md`: every file this Task writes, section by section, and five behaviors from a live run. Made with the spec playbook. Its rules 1 to 9 and its examples are each a requirement.
- The behaviors of `plan/plan-46/demos/02-where-a-request-goes.spec.md` for every path except "a job that changes the project", which goes to `figure-it-out` until Task 46.2.
- **Practice run.** In a test home that installed the stack from the README, on a copy of `recipe-box`, a scripted user sends, in one chat: `/cross-mode how does the shopping list get built?`, "find everything wrong with recipe-box" (stopped once the door has opened), "is my recipe app a mess?" (stopped once the door has opened), "how do other apps do login?", "make a plan for dark mode" and "move every screen to the new router" (stopped once `figure-it-out` is read). A fresh judge reads the transcript against the spec's behaviors and demo 02's paths; two judges on different models score the replies against rules 5 to 11 of `../demos/01-a-day-with-cross-mode.spec.md`.
- Must-haves 1, 7 and 8 of the plan hold after this Task.


## Current Delta
- `skills/cross-mode/SKILL.md` is 7 lines with no body.
- `skills/cross-mode/playbooks/` holds ten empty files from the old plan 13.
- poteto-mode's `SKILL.md` and `investigation.md` exist only in the pstack plugin, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/skills/poteto-mode/`.
- `ADAPTED.md` has no poteto-mode row; `docs/skill-catalogue.md` and `docs/picking-a-skill.md` have no `/cross-mode` row; `README.md` L230 says the skill is empty.


## How 
- Copy poteto-mode 0.15.36's text line for line and change only what `task-1-demos/01-the-front-door.spec.md` rules 3 to 5 list (ADR 0021).
- `principle-shaping-or-settled-work` is named in brackets at the design bullet of `## Working Rules`; the three shared rules are listed in `## Principles` under **This stack**.
- Doors open as `rules/cross-doors.md` way 4 says; that file does not change.
- Text Checks in `test/cross_mode/` for every rule of the spec, including a line-by-line comparison of `investigation.md` and of the copied `SKILL.md` sections with pstack 0.15.36 that allows only the listed changes; Area map `test/coverage/cross-mode.md`.
- Must-have 8 of the plan (lines no rule touches stay word for word).

### How out of scope
- Rewording pstack's text beyond the listed changes.
- Any line about Job PRs, helpers or tests.



## Context
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] Plan: Skills that ask before they start: https://github.com/rosscarmen71/cross-stack/issues/76
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [map] Plan: /cross-critique: https://github.com/rosscarmen71/cross-stack/issues/93
- [auto-yes] 🟡 "First door straight away, ask before another" read per request (plan Context).
- [auto-yes] Research while off → one or two trusted pages, marked as a guess.
- [auto-yes] A plan or map request → no door and no offer of it; an offer to do the job itself.



## Other Specs
- `plan/plan-46/task-1-demos/01-the-front-door.spec.md`
- `plan/plan-46/demos/01-a-day-with-cross-mode.spec.md` rules 1 to 11
- `plan/plan-46/demos/02-where-a-request-goes.spec.md`
