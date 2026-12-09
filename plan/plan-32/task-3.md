# Sub-plan: Builds and judges read the one set

**plan-id:** 32  ·  **task-id:** 32.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 32.2

**After this you can:** build a plan on a one-set project, and see the judge find each Task's Checks, run-only Checks deleted at the end with their last result, and a dropped plan's Checks follow your keep or take out.

## Goal
`/cross-execute`, the judge and the hook work with a one-set project as they do with an old one: a Task's Checks come from `check-coverage-maps --task`, the end of a plan and a dropped plan open the playbook's two sections, and builders still never see the layer.

## Why
- **Why the user wants this:** Checks filed by plan go stale when later plans change them, with no way to manage them, and the user wants to see everything about one part of the project together and trace every plan.
- **Why this result:** from [How are Checks organised over time?](https://github.com/rosscarmen71/cross-stack/issues/41): Checks that only matter during a build are deleted when it finishes, a dropped plan asks keep or take out with a recommendation, and a paused plan asks nothing.
- **Why this approach:** the readers change only where they named the per-plan map, so old projects keep working.

## Out of scope
- Taking a dropped plan's work out of the project.
- Writing Checks Task by Task ([Plan: Tests one Task at a time](https://github.com/rosscarmen71/cross-stack/issues/85)) and the Layer View.

## Permissions
- Old Checks that freeze the text of a skill, agent or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
Path 8 and paths 9 to 12 of `demos/01-what-happens-to-a-check.html` land on the outcome shown, during a real build, and the judge and the hook work in both layouts.

### Final Verification
- `plan/plan-32/task-3-demos/01-builds-and-judges.spec.md`: what changes in each reader, and practice run 3. Made with the spec playbook.
- Practice run 3: a plan is dropped after one Task is in main and the scripted user keeps it; a Check labelled `cross-mode · <date>` already sits in the layer; a second plan finishes with a run-only guard. The layer ends with `kept after drop` and `last result` rows, the `cross-mode` Check untouched, and the checker passing. (Must-have 1)
- In a one-set project, `verification-layer-paths.txt` lists `coverage/`, every Area folder and every Check file that `List all` reports outside them, and the hook blocks a builder from each.
- The judge finds a Task's Target Checks with `--task` in a one-set project and in the plan's map in an old one.
- Two judges on different models score run 3 against demo 01, and the user reads the results.
- Every guide names the one set where it named the per-plan map, and old guards pass. (Must-have 5)

## Current Delta
- `skills/cross-execute/SKILL.md` L70–71, L91–92, L148; `playbooks/handle-verification.md` L20, L34–36; `playbooks/handle-task.md` L11: the per-plan map and its per-Task commands. Nothing reads run-only Checks at the end or handles a dropped plan's Checks.
- `agents/cross-judge-chef/AGENT.md` L26–28: Target Checks and the whole-layer command from the plan's map.
- `agents/hooks/guard-verification-layer.py` L22, L91–93, L263.
- `docs/plan-files.md` L26, L41, L45, L53, `README.md` L28, `docs/picking-a-skill.md` L16, `docs/skill-catalogue.md` L10, `docs/principles.md` L239, `.claude/skills/verify-cross-skills/SKILL.md` L47, L60.

## How
- Each reader gains one branch: in a one-set project, use the Layer File and `check-coverage-maps --task`; otherwise as today.
- `/cross-execute` wrap-up reads **When a plan finishes** on the Plan Branch, before it opens the plan's final PR into main, so run-only Checks are deleted in that PR and never reach main. When the user discards a plan with Tasks in main, it reads **When a plan is dropped**, asks keep or take out with a recommendation (keep, unless the user said the work is unwanted), and passes the answer to a Verification Handler.
- The hook keeps reading `verification-layer-paths.txt`. Only what `/cross-execute` writes into it changes.

### How out of scope
- A new hook.

## Context
- [order] Last Task. It updates every guide.

## Other Specs
- Paths 8 to 12 of demo 01, word for word.
