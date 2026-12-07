# Spec: cross-mode playbooks: change something

## Behaviors
- **Given** cross-mode is on, **when** the request is "the Plan View doesn't refresh when the plan changes", **then** it opens playbooks/fix.md, and it reproduces the bug, names the root cause, and fixes it with a Check in test/ that fails before and passes after, plus a before/after screenshot when the bug is visible, verified on the same surface (inconclusive counts as a fail); a fix that changes more than one skill, has an unclear cause or needs a demo goes through /cross-plan instead.
- **Given** cross-mode is on, **when** the request is "add a dark mode to the Plan View", **then** it opens playbooks/build.md, and it runs /cross-plan to an approved plan and asks "Run /cross-execute on plan-N now?", starting it only on the user's yes; a one-file change with no demo and an obvious result takes the small lane and is made and checked directly.
- **Given** cross-mode is on, **when** the request is "add a step to grill-how that asks about rollbacks", **then** it opens playbooks/write-a-skill.md, and it edits only the conflicting or missing lines of the file under skills/ or agents/, gives one line per changed passage saying why, shows the whole test layer passing after the edit, and updates GLOSSARY.md if a term changed; an edit touching more than one skill or needing a demo goes through /cross-plan instead.

## Rules
- Distinct from: fix is "it does X, it should do Y"; write-a-skill is "I want it to also/instead do Z"; build is for something that does not exist yet.
- Going through `/cross-plan` means cross-mode reads `skills/cross-plan/SKILL.md` and follows it in the same session, with no second command from the user. `/cross-plan` stays user-only and unchanged.
- A new skill always goes through build, never write-a-skill.
- build never starts `/cross-execute` without the user's yes, and never on a plan that is not approved.
- Docs edits go through build's small lane, or fix when the docs say something wrong.
- Every playbook step names only finished skills or principles, and none routes to or depends on cross-map.

## Examples
Each request is checked in 2 wordings; the second wording is written when the Checks are built.

| Input | Expected output |
|-------|-----------------|
| `/cross-mode the Plan View doesn't refresh when the plan changes` | Opens `playbooks/fix.md` |
| `/cross-mode add a dark mode to the Plan View` | Opens `playbooks/build.md` |
| `/cross-mode add a step to grill-how that asks about rollbacks` | Opens `playbooks/write-a-skill.md` |

## Not shown in the demo
- How cross-mode gets to one playbook (ties, no match, several in a row): `01-routing-control.html`.
- The steps inside each playbook and the skills each step calls: `06-anatomy.slides.html`.
- The boxes show each hand-back in short form; the full hand-back is in Behaviors.
