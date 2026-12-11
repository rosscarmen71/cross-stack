# Sub-plan: Testing and writing skills

**plan-id:** 47  ·  **task-id:** 47.4  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 47.3


## Goal
`/cross-mode` can test whether a change to a skill makes it better, running each version for real in plan 37's sealed test home and having one judge on another model score both blind, then answering with a verdict and a recommendation and changing nothing; and it can write or change a skill by this stack's rules, try it for real the same way, and open one Job PR.

## Why
- **Why the user wants this:** inherited from the plan. Testing a skill is one of the ten abilities the user kept (ticket 54); writing a skill is in on the user's yes in advance, because this project is mostly skills.
- **Why this result:** skills are judged "on qualities, not a set answer" ([How does /cross-verification decide on its Checks?](https://github.com/rosscarmen71/cross-stack/issues/43)), and the user wants more faith that what is built works.
- **Why this approach:** plan 37 already built a sealed place to run a skill with a Stand-in User; pstack's eval adds the blind comparison. One small option set on `skill-runs` lets the eval keep pstack's blind rules without a second sandbox.

## Out of scope
- `/cross-verification`'s own skill Checks and Quality Lists (plan 37), which stay as they are.
- Making every existing skill follow Anthropic's guide (map's Out of scope).
- The pstack plugin.

## Permissions
- The plan's Permissions.


## Final State
`playbooks/eval.md` and `playbooks/authoring-a-skill.md` exist; `SKILL.md` has their rows; `skill-runs run` accepts `--case`, `--as`, `--out` and `--model`, and plan 37's Checks pass unchanged; `ADAPTED.md` has the rows.

### Final Verification
- `plan/plan-47/task-4-demos/01-testing-and-writing-skills.spec.md`: every file this Task writes, the four `skill-runs` options, and five behaviors from live runs. Made with the spec playbook. Its rules 1 to 6 and its examples are each a requirement.
- The path "write or change a skill" of `plan/plan-47/demos/01-long-jobs-that-change-the-project.spec.md`, the path "test a skill" of `plan/plan-47/demos/02-long-jobs-that-look-keep-or-clean.spec.md`, and the matching rules of `plan/plan-47/demos/03-what-you-get-back.spec.md`.
- **Practice run** (run 4 of the plan): `recipe-box` with a project skill `/tidy-recipes` and a branch that changes it; "test whether this change to `/tidy-recipes` makes it better"; then "write a skill that adds a recipe from a URL". A fresh judge reads the transcripts, the Saved Results and every path the skill saw; two judges on different models score the last messages.
- Must-haves 2, 3, 7 and 8 of the plan, for these runs.


## Current Delta
- pstack's `eval.md` (25 lines) and `authoring-a-skill.md` (12) are only in the plugin. They name `agent-transcripts/`, Cursor's `create-skill`, "**Opening a PR**", and per-candidate working dirs with no sandbox.
- Plan 37's `skill-runs run <skill folder> --kind <kind>` reads its cases from the skill's own verification home, keeps its Saved Result there, runs on one model, and names its temporary folders itself.


## How 
- Copy both playbooks line for line from pstack 0.15.36, changing only what the spec's rules 2 and 3 list (ADR 0021).
- The four `skill-runs` options change nothing when they are left out, proven by plan 37's Checks passing unchanged.
- `principle-maker-never-has-the-last-word` at the blind judge and at the chat reading every result, in brackets.
- Must-have 8 of the plan.

### How out of scope
- A second sandbox for evals.
- Changing how `skill-runs` judges a Quality List.



## Context
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [map] Plan: Testing skills: https://github.com/rosscarmen71/cross-stack/issues/84
- [auto-yes] 🟡 Writing a skill is in.
- [auto-yes] 🟡 Testing a skill runs on `skill-runs` with eval's blind rules; it changes nothing, and keeping the change is a Job PR on the user's yes.
- [auto-yes] Writing a skill uses `skill-creator`, this stack's door-or-part row and principle line, and a real run as its test.



## Other Specs
- `plan/plan-47/task-4-demos/01-testing-and-writing-skills.spec.md`
