# Sub-plan: Recopy the pstack skills

**plan-id:** 7  ·  **task-id:** 7.1  ·  **Date:** 2026-12-02  ·  **Status:** discarded

**depends-on:** 

## Goal
`architect`, `arena`, `interrogate` and `why` match pstack 0.15.36, and `correct` is added, each differing only by the repo's adapter edits.

## Why
- **Why the user wants this:** Inherited from plan 7: the user loves how pstack corrects problems and makes clean, minimal decisions; PRs are too big to review; the user keeps having to tell the chat about merges and stale branches.
- **Why this result:** Inherited from plan 7.
- **Why this approach:** Inherited from plan 7 (ADR 0015 for branches). The fix ladder and decisions (Tasks 7.7, 7.8) call these skills, so they must be pstack's real versions.

## Out of scope
- Any change to how cross-execute calls these skills (Tasks 7.7, 7.8).
- `blast-radius` and `sharpen` in `skills/third-party/pstack/` (unchanged).
- Docs (Task 7.9).

## Permissions
- Task 7.1 may copy pstack's skill text (including `correct`) into the repo, as long as the notice in `skills/third-party/pstack/THIRD_PARTY_LICENSE.md` stays and covers the new copies.

## Final State
The five skills in `skills/` are pstack 0.15.36's text, `references/` included, with only the adapter edits.

### Final Verification
- Demo `plan/plan-7/task-1-demos/01-pstack-copies.slides.html` (+ `.spec.md`): today's stubs against pstack, the adapter edits, why without outside sources, what done looks like. Playbook: `slides`.
- **NN · Faithful copies** (plan 7): a diff of each of the five against pstack 0.15.36 shows only adapter-edit lines.
- `skills/architect/references/` and `skills/why/references/` hold every file of pstack's matching folders.
- No file outside this Task's file scope changes.

## Current Delta
- Gap 11: `skills/architect/SKILL.md` is 9 lines against pstack's 81, `skills/why/SKILL.md` 7 against 100, `interrogate` differs by 5 lines and `arena` by 4; `skills/correct/` does not exist.

## How
- Copy each pstack 0.15.36 `SKILL.md` (and `references/`) over the repo's, then apply only the adapter edits: remove `disable-model-invocation: true`; point the adapter link at `../third-party/pstack/claude-code.md` (`../../third-party/…` inside `references/`); remove clauses naming `poteto-mode`.
- `why` keeps pstack's text; with no outside sources configured it uses git history only.

### How out of scope
- Rewording, shortening or "improving" pstack's text.

## Context
- [pstack] pstack lives at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/`.

## Other Specs
- Plan 7's non-negotiables apply.
