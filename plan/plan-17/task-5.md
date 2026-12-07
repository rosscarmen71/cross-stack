# Sub-plan: Solve and improve

**plan-id:** 17  ·  **task-id:** 17.5  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 17.1

## Goal
`correct`, `figure-it-out`, `swarm`, `sharpen`, `reflect` and `show-me-your-work` work in Claude Code from this repo, and ask before acting when Claude started them.

## Why
- **Why the user wants this:** Inherited from plan 17: the user's stack is bad at problem-solving, and they like how pstack problem-solves.
- **Why this result:** These are the skills that work through hard problems and stop repeated mistakes.
- **Why this approach:** Inherited from plan 17 (ADR 0021): in-place edits keep every behavior and a small diff against the source.

## Out of scope
- Wiring `correct` or `reflect` into `/cross-execute`.
- Any `skills/cross-*` file.

## Permissions
- Tools needed for testing may be installed only in a temporary folder that is deleted afterwards. Nothing is added to the user's Mac or Claude Code settings. If a tool cannot be installed that way, stop and ask the user.
- Test installs and live runs use a temporary home folder, never the user's real `~/.claude`. If a live run cannot work that way, stop and ask the user.

## Final State
The six skills are in `skills/`, adapted from pstack 0.15.36, and the unchanged copy of `sharpen` is gone from `skills/third-party/pstack/`.

### Final Verification
- `plan/plan-17/task-5-demos/01-solve-improve.slides.html` (+ `.spec.md`). What this Task changes, with real lines from the source before and after, and what done looks like. Playbook: slides.
- **S3, live:** in a clone of this repo, `/correct the verification hook keeps refusing writes that are allowed` cites `e66bbbb` and `bfce77c`, adds a guard, and shows it failing on the code from before one of those fixes and passing on today's (Demo A).
- **NN7:** every commit, file and line cited in the S3 transcript exists and says what the answer claims.
- **NN9, live:** when Claude starts `correct` on its own, it asks before its first commit.
- **NN10:** `reflect` and `show-me-your-work` read only the current project's chats.
- `swarm` runs its workers on this computer, in separate worktrees when they write files, and says so.
- **NN1:** a Judge lists each original's behaviors and finds none missing or partial, apart from the changes plan 17 approves.
- **NN2:** the Markdown has no Cursor-only instruction, and the scripts no Cursor path or command.
- **NN3:** every skill, agent or file named exists in this repo or in Claude Code, or is on plan 17's in-scope list. Task 17.10 checks that they all exist.
- The text uses no word in the sense `GLOSSARY.md` says to avoid.
- None of these skills has `disable-model-invocation: true`, so Claude can start them.
- **NN9:** Any of these skills that can commit, push, merge, delete or post has this line: "If you started this skill on your own, ask the user before you commit, push, merge, delete or post anything."
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Current Delta
- `correct`, `figure-it-out`, `swarm`, `reflect` and `show-me-your-work` do not exist here.
- `sharpen` is an unchanged copy in `skills/third-party/pstack/`.
- `reflect` has 15 lines that name Cursor things, `swarm` 2 and `show-me-your-work` 1.
- `figure-it-out` and `swarm` say "artifact", which `GLOSSARY.md` avoids.

## How
- Adapt in place (ADR 0021): keep the source's text line for line, and change only lines that name Cursor things, use a word `GLOSSARY.md` avoids, or name a skill that is left out. Remove such a clause rather than reword around it.
- Adapt from the pinned source, pstack 0.15.36 or `cursor-team-kit`, at commit `05b4917`. Translate Cursor names with `skills/third-party/pstack/claude-code.md`.
- Use `opus` where the source defaults to Opus and `sonnet` where it defaults to Grok. A role line in `~/.claude/rules/pstack-models.md` overrides the default.
- Move `sharpen` to `skills/sharpen/`.
- `reflect` uses `skill-creator` where pstack uses Cursor's `create-skill`, and looks for skills in `.claude/skills/` and `~/.claude/skills/`.
- `reflect` keeps asking for approval before it edits a skill.

### How out of scope
- Rewording, shortening or "improving" text that breaks no rule.

## Context
- [scope] The user is planning many changes to the existing workflows and cross skills, so nothing here is wired into them.

## Other Specs
- Plan 17's non-negotiables apply.
