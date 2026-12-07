# Sub-plan: Fix mode

**plan-id:** 16  ·  **task-id:** 16.3  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 16.2

## Goal
With `fix`, have every Proven Break that may be fixed repaired by pstack's agent on a separate branch, attack again with fresh attackers, and stop by the agreed rules.

## Why
- **Why the user wants this:** The user wants code that is "bulletproof": one skill they can run that finds every reason a scope is not, and rips it to shreds trying to break it.
- **Why this result:** No reason given beyond accepting the recommended options.
- **Why this approach:** The user "really, really" likes how pstack makes improvements, and asked to build on it.

## Out of scope
- New ways of finding breaks.
- Pushing, merging or opening a pull request.
- Copying pstack files into the repo.

## Permissions
- The agents may link the new skill and its agent into `~/.claude/skills/cross-critique` and `~/.claude/agents/cross-critique-chef.md`, the way the README's Install steps do. They may change nothing else in `~/.claude`.

## Final State
A fix run ends with a branch `critique/<nn>-<slug>` of tested fixes, a report that explains every Fix Round and the state of every break, and the user's own branch and files unchanged except for the report.

### Final Verification
- `plan/plan-16/task-3-demos/01-fix-and-held-breaks.html` + `.spec.md`: answering a held break, a rejected fix, and pstack not installed. Playbook: `interactive-prototype`.
- `plan/plan-16/demos/03-finding-tree.html` + `.spec.md`: the three paths with fix mode behave as shown. Playbook: `decision-tree`.
- `plan/plan-16/demos/04-fix-rounds-tree.html` + `.spec.md`: all 4 paths behave as shown. Playbook: `decision-tree`.
- `plan/plan-16/demos/07-fix-mode-run.gif` + `.spec.md`, and the "With fix" scenario of `01-example-report.html`: the chat and report match. Playbooks: `video`, `interactive-prototype`.
- Plan non-negotiables 4, 5, 6 and 7, each with its **Verify by**.
- For every fixed break, the commit with the failing test comes before the commit with the fix.
- With no pstack agent installed, the run says so before any attack and offers a report-only run.

## Current Delta
- Nothing in the repo fixes a Proven Break outside a `/cross-execute` run.
- pstack's bug-fix playbook ends with "Run **Opening a PR**" (step 6), which this plan forbids.
- Nothing detects a weakened test. It is only a written rule.

## How
- Put the steps in `skills/cross-critique/fix-mode.md`, outside `playbooks/`, so any later playbook can use them. `SKILL.md` reads it only when `fix` was typed.
- The fixer is a fresh `poteto-agent` per break if installed, otherwise `pstack:poteto-agent`.
- The fixer's brief: follow the bug-fix playbook with the proof as the repro; commit the failing test first, then the fix; **stop after step 5: do not push and do not open a pull request**; change only files in the scope, plus new tests; stop and report if the fix needs more.
- Fixes are made one at a time on the fix branch, in its own worktree, because they share a branch.
- The fix branch starts from the current commit. With uncommitted or untracked work, its first commit is a snapshot of it. The user's index, files and branch are never touched.
- Run the project's tests before round 1 and after each round. Every test that passed before must still pass. Then a fresh `cross-judge-chef` reads only the round's changes to tests, and rejects a deleted test, a removed assertion or a looser one. The judge's brief says to do this instead of the steps in its `AGENT.md`, which are for `/cross-execute` verdicts; that file is not changed. A rejected fix is removed from the branch and its break is "left".
- Each round's attackers are new agents, and attack the fix branch by following `playbooks/code-review.md`.
- Stop at 0 new Proven Breaks or after round 3. Then ask once about each Held Break. A `yes` is fixed and attacked again, even after round 3.
- ADR 0022 says why the fixer may write tests here.
- **Links into `~/.claude`:** a link made for testing may point to a run's worktree. Before that worktree is removed, the link is pointed at the project root or deleted, so none is left broken.
- Use the terms in `GLOSSARY.md`: Attack Area, Proven Break, Unproven Item, Coverage Grid, Critique Report, Fix Round, Held Break.

### How out of scope
- How attackers find and prove breaks (16.2).

## Context
- [how] The user asked that "every single time it finds a way to break it", it gets patched "using the principles and philosophy" of pstack, "if not" pstack itself.
- [how] Plan 17 uninstalls the pstack plugin and moves its agent into this repo as `poteto-agent`.

## Other Specs
- If the project has no tests, the new failing tests are the first ones, and the report says there was nothing to compare with.
- `skills/interrogate/` and every other existing skill stay unchanged. **Verify by:** no differences in those folders.
