# Sub-plan: Front door

**plan-id:** 16  ·  **task-id:** 16.1  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** none

## Goal
Turn what the user types after `/cross-critique` into an exact scope, mode and playbook, or stop with a one-line reason before anything is attacked.

## Why
- **Why the user wants this:** The user wants code that is "bulletproof": one skill they can run that finds every reason a scope is not, and rips it to shreds trying to break it.
- **Why this result:** No reason given beyond accepting the recommended options.
- **Why this approach:** The user "really, really" likes how pstack makes improvements, and asked to build on it.

## Out of scope
- Attacking code, writing a report, and fixing (16.2 and 16.3).
- Any doc outside `skills/cross-critique/` (16.4).

## Permissions
- The agents may link the new skill and its agent into `~/.claude/skills/cross-critique` and `~/.claude/agents/cross-critique-chef.md`, the way the README's Install steps do. They may change nothing else in `~/.claude`.

## Final State
`skills/cross-critique/SKILL.md` exists. Given any command form, it shows the resolved scope, mode and playbook, asks when the words are unclear, or stops with a reason.

### Final Verification
- `plan/plan-16/task-1-demos/01-front-door.html` + `.spec.md`: type any command and see the resolved scope, the question or the stop. Playbook: `interactive-prototype`.
- `plan/plan-16/demos/02-scope-tree.html` + `.spec.md`: all 7 paths behave as shown. Playbook: `decision-tree`.
- The words work in any order: `plan 7 fix` and `fix plan 7` give the same scope and mode.
- A project without git stops before any attack and says why.
- Claude never starts the skill on its own.
- A stopped run changes nothing in the project.
- A second playbook placed in `playbooks/` can be used without changing `SKILL.md`.

## Current Delta
- `skills/cross-critique/` exists but is empty, so there is no `SKILL.md`.
- Nothing in the repo turns typed words into code to attack. `skills/interrogate/SKILL.md` uses only what the user names or the branch diff.

## How
- Create `skills/cross-critique/SKILL.md`, laid out like `skills/cross-research/SKILL.md` (Goal, Non-Negotiables, Input, Output, numbered steps).
- Frontmatter sets `disable-model-invocation: true`.
- Free words in any order, no `--flags`: `whole`, `plan N`, a path, `fix`. Unclear words, or more than one scope, make it ask.
- `plan N` counts as executed when its status is `done`. What it built is the files in its Road Map's `File scope` that exist now.
- New changes are the branch's changes since its merge base with `main`, plus uncommitted and untracked files.
- `SKILL.md` holds what every playbook shares: scope, mode, report file and the end-of-run check. How to attack belongs in the playbook.
- **Links into `~/.claude`:** a link made for testing may point to a run's worktree. Before that worktree is removed, the link is pointed at the project root or deleted, so none is left broken.
- Use the terms in `GLOSSARY.md`: Attack Area, Proven Break, Unproven Item, Coverage Grid, Critique Report, Fix Round, Held Break.

### How out of scope
- How attackers are started, and the fix branch.

## Context
- [scope] The user wants to name a section, or have everything looked at "with the focus on something that was just" created.

## Other Specs
- `SKILL.md` may name the playbook, report and fix steps that 16.2 and 16.3 add. Those Tasks fill them in.
