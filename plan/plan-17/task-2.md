# Sub-plan: Restore the working skills

**plan-id:** 17  ·  **task-id:** 17.2  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 17.1

## Goal
`why`, `architect`, `arena`, `interrogate`, `tdd`, `in-your-own-words`, `create-verification-skill` and `maintain-verification-skill` do everything their pstack originals do, in Claude Code.

## Why
- **Why the user wants this:** Inherited from plan 17: the user's stack is bad at problem-solving, and they like how pstack problem-solves.
- **Why this result:** Most of the lost problem-solving is here: `why` is 7 of 808 lines and `architect` 9 of 191.
- **Why this approach:** Inherited from plan 17 (ADR 0021): in-place edits keep every behavior and a small diff against the source.

## Out of scope
- How the cross skills call these skills.
- The principles (Task 17.3).
- Any `skills/cross-*` file.

## Permissions
- Tools needed for testing may be installed only in a temporary folder that is deleted afterwards. Nothing is added to the user's Mac or Claude Code settings. If a tool cannot be installed that way, stop and ask the user.
- Test installs and live runs use a temporary home folder, never the user's real `~/.claude`. If a live run cannot work that way, stop and ask the user.

## Final State
The eight skills hold every behavior of pstack 0.15.36, `why` and `architect` have their `references/` folders back, and `arena`'s judge runs with Claude models only.

### Final Verification
- `plan/plan-17/task-2-demos/01-working-skills.slides.html` (+ `.spec.md`). What this Task changes, with real lines from the source before and after, and what done looks like. Playbook: slides.
- **S1, live:** in a clone of this repo, `/why why did the verification hook start blocking Verification Handlers?` cites `848cdc3` and `bfce77c` and PR #29, marks its guesses as inferences, and says what the record does not answer (Demo A).
- **NN7:** every commit, PR, file and line cited in the S1 transcript exists and says what the answer claims.
- All 17 missing and 11 partial rows for `why`, `architect` and `arena` in `plan/plan-17/demos/06-behavior-audit.html` are kept.
- `skills/why/references/` and `skills/architect/references/` hold every file of pstack's matching folders.
- `arena` picks a judge on a different Claude model from the parent when only Claude models are available.
- `arena` and `create-verification-skill` no longer tell the agent to read `claude-code.md`.
- **NN1:** a Judge lists each original's behaviors and finds none missing or partial, apart from the changes plan 17 approves.
- **NN2:** the Markdown has no Cursor-only instruction, and the scripts no Cursor path or command.
- **NN3:** every skill, agent or file named exists in this repo or in Claude Code, or is on plan 17's in-scope list. Task 17.10 checks that they all exist.
- The text uses no word in the sense `GLOSSARY.md` says to avoid.
- None of these skills has `disable-model-invocation: true`, so Claude can start them.
- **NN9:** Any of these skills that can commit, push, merge, delete or post has this line: "If you started this skill on your own, ask the user before you commit, push, merge, delete or post anything."
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Current Delta
- `why`: 9 behaviors missing, 4 partial, and no `references/`.
- `architect`: 8 missing, 5 partial, and no `references/`.
- `arena`: 2 partial. Its judge is skipped when every model is Claude, and it lost its pointer to `poteto-mode`'s Subagents section.
- `create-` and `maintain-verification-skill` write to and look in `.cursor/skills/`.
- `arena`, `create-` and `maintain-verification-skill` have `disable-model-invocation: true`.

## How
- Adapt in place (ADR 0021): keep the source's text line for line, and change only lines that name Cursor things, use a word `GLOSSARY.md` avoids, or name a skill that is left out. Remove such a clause rather than reword around it.
- Adapt from the pinned source, pstack 0.15.36 or `cursor-team-kit`, at commit `05b4917`. Translate Cursor names with `skills/third-party/pstack/claude-code.md`.
- Use `opus` where the source defaults to Opus and `sonnet` where it defaults to Grok. A role line in `~/.claude/rules/pstack-models.md` overrides the default.
- Start `why` and `architect` again from pstack 0.15.36, `references/` included, then make the minimal edits.
- In the other six, change only lines that break a rule, and restore `arena`'s pointer to `poteto-mode`.

### How out of scope
- Rewording, shortening or "improving" text that breaks no rule.

## Context
- [scope] The user is planning many changes to the existing workflows and cross skills, so nothing here is wired into them.

## Other Specs
- Plan 17's non-negotiables apply.
