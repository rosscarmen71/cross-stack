# Sub-plan: Attack and report

**plan-id:** 16  ·  **task-id:** 16.2  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 16.1

## Goal
Attack every part of the resolved scope across the 12 Attack Areas plus `Other`, prove each break by re-running it, and leave a complete Critique Report. No project code changes.

## Why
- **Why the user wants this:** The user wants code that is "bulletproof": one skill they can run that finds every reason a scope is not, and rips it to shreds trying to break it.
- **Why this result:** No reason given beyond accepting the recommended options.
- **Why this approach:** The user "really, really" likes how pstack makes improvements, and asked to build on it.

## Out of scope
- Fixing anything (16.3).
- Attacking markdown.
- Changing `skills/interrogate/` or `skills/arena/`.

## Permissions
- The agents may link the new skill and its agent into `~/.claude/skills/cross-critique` and `~/.claude/agents/cross-critique-chef.md`, the way the README's Install steps do. They may change nothing else in `~/.claude`.

## Final State
A report-only run goes from scope to finished report: it shows the number of attackers, attacks every bundle, re-runs every claim, writes `critique/<nn>-<slug>.md`, shows the chat summary and deletes the attackers' copies.

### Final Verification
- `plan/plan-16/task-2-demos/01-attack-run.html` + `.spec.md`: steps from the number of attackers to the written report. Playbook: `interactive-prototype`.
- `plan/plan-16/demos/01-example-report.html` + `.spec.md`: the chat summary and report match it in the scenarios "Report only", "Nothing breaks" and "Run incomplete". Playbook: `interactive-prototype`.
- `plan/plan-16/demos/05-end-of-run-tree.html` + `.spec.md`: all 3 paths behave as shown. Playbook: `decision-tree`.
- `plan/plan-16/demos/03-finding-tree.html` + `.spec.md`: the two paths without fix mode behave as shown. Playbook: `decision-tree`.
- Plan non-negotiables 1, 2, 3, 8, 9 and 10, each with its **Verify by**.
- With more than 20 attackers, the run waits for the user's yes. On no, nothing is attacked.
- Every proof in the report still runs after the attackers' copies are deleted.
- Test files get grid rows. Markdown files get `–` in every column.

## Current Delta
- No playbook, attacker agent or report template exists.
- `skills/interrogate/SKILL.md` has no Attack Areas, covers only a diff, and tells adversaries to "leave out anything you did not run", which would empty the Unproven list.
- `agents/` has no agent for attackers started by a hand-run skill.

## How
- `playbooks/code-review.md` reads `skills/interrogate/SKILL.md` and follows its Fan out and Verify steps, with the changes listed here. It reads Cursor names through `skills/third-party/pstack/claude-code.md`.
- **Change to the brief:** replace "Leave out anything you did not run" with: report what you did not run, or could not make fail, as an Unproven Item, with what you tried or why you did not run it.
- **Change to Verify:** a claim that does not fail again becomes an Unproven Item instead of being dropped.
- The playbook lists all 12 Attack Areas, each with what triggers it and how a break in it is usually proven, from `plan/plan-16/research-03-attack-areas.md`.
- One grid row per file; a file over about 800 lines is split into its main sections. Files are bundled into groups of about 800 lines, and each attacker takes one bundle and every Attack Area that applies to it.
- Focused code, a named section and `whole` get one attacker per model on the `interrogate reviewers` line of `~/.claude/rules/pstack-models.md`, or opus, sonnet and haiku when the line is missing. In focused mode, the rest gets 1 attacker per bundle, taking turns through those models. Attackers of focused code also follow it into the code that calls it, through the blast-radius area.
- At most 10 agents at once, in batches.
- Create `agents/cross-critique-chef/AGENT.md`: `disallowedTools: Agent`; works only in the git worktree its brief names, which includes uncommitted and untracked files; never fixes; returns a result for every Attack Area it was given.
- The main session re-runs every claim in a clean worktree, merges duplicates, and sets the severity from the plan's four definitions.
- Each proof is self-contained: any script it needs is written out in the report. A proof that writes files does so in a temporary folder, so running it never changes the user's project.
- `templates/critique-report.md` holds the report's sections in the order demo 01 shows, with the date inside. `<nn>` is the next free two-digit number in `critique/`.
- Secrets are cut to their first 4 characters before anything is written or shown.
- **Links into `~/.claude`:** a link made for testing may point to a run's worktree. Before that worktree is removed, the link is pointed at the project root or deleted, so none is left broken.
- Use the terms in `GLOSSARY.md`: Attack Area, Proven Break, Unproven Item, Coverage Grid, Critique Report, Fix Round, Held Break.

### How out of scope
- Branches, commits and Fix Rounds.

## Context
- [what] The user wants it "ruthless": "trying to break things and seeing what breaks".

## Other Specs
- The planted-break project and its answer key belong to the Verification Layer. The agent that does this Task never sees them.
- `skills/interrogate/` and every other existing skill stay unchanged. **Verify by:** no differences in those folders.
