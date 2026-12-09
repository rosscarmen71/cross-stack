# Sub-plan: Chat, opening and saving

**plan-id:** 30  ·  **task-id:** 30.3  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 30.2

## Goal
When a person asks for research, the chat gives the key points and the page opens by itself when it is done. "save that" works at any later point in the chat, a run that stops partway is marked, and another skill still gets only the text.

## Why
- **Why the user wants this:** the user finds drawn HTML pages far easier to follow than text, and with text alone would have a hard time understanding a report. Plan 27 writes everything a report says as text, and this plan decides how the user reads it.
- **Why this result:** the chat lets the user act without opening anything, and they always know where the full report is. Saving can be decided after reading. Another skill gets the text it can use.
- **Why this approach:** the skill the person typed makes the page after the Research Agent hands back its text, so the Research Agent and other skills work as before.

## Out of scope
- The page itself (Task 30.2).
- Everything in the plan's `out of scope`.

## Permissions
- Old Checks that expect the whole report pasted into the chat (in `test/plan_1/`, `test/plan_5/` and `test/helpers/research_report.py`) may be changed to expect the key points and the link. No other old Check may be loosened.

## Final State
`/cross-research`, `find-best-practice` and `research-options` behave as global demos 02 and 03 show. The guides describe the chat and the Report Page.

### Final Verification
- `plan/plan-30/demos/02-pretend-chats.html` and `plan/plan-30/demos/03-when-research-finishes.html` (+ their specs).
- `plan/plan-30/task-3-demos/01-chat-message.html` (+ `.spec.md`): the parts of the chat message for each kind of research, with what each part must hold. Made with the interactive-prototype playbook.
- **Must-have 3:** a pretend call with a `Caller:` line writes no page file and opens nothing, and the text returned equals the Research Agent's text.
- **Must-have 4:** in a throwaway git project, an unsaved run leaves `git status --porcelain` empty. "save that" writes `research/<nn>-<slug>.md` and `.html`, `git status --porcelain` is still empty, and no tracked file changed.
- **Must-have 5:** for each of the 7 sample reports, the chat message has what to follow and why (or the directions), the link and the saved line, and a judge who never opens the page can say what to follow and why.
- A run that stopped partway starts its chat message with "stopped partway" and names the missing part, and its page has the same warning.
- Saying "save" when asking still saves, as today.
- The guides (`README.md`, `docs/skill-catalogue.md`, `docs/picking-a-skill.md`, `docs/architecture.md` and `.claude/skills/verify-cross-skills/features/research-reports.md`) describe the key points and the Report Page, not a pasted report.

## Current Delta
- `skills/cross-research/SKILL.md` step 7 pastes the whole report unchanged for every caller. Saving is decided only by `Save:` when asking. A stopped run ends with a question or a restart, and nothing is marked. The small skills (plan 27) return the same.

## How
- Step 7 splits by caller. A skill caller gets the text unchanged, as today. A person gets the key points, and the page is made with 30.2's script in the system's temp folder and opened with the system's own "open" command.
- "save that" copies the text and the page to `research/<nn>-<slug>.md` and `.html` with plan 27's numbering, after adding `research/` to `.git/info/exclude` if it is missing.
- `find-best-practice` and `research-options` follow the same step when typed.
- Must-have 1: nothing runs research. The pretend chats use the 7 sample reports.

### How out of scope
- Changing any place that says research is off.

## Context
- [doors] The small skills stay locked doors, as plan 27 left them.

## Other Specs
- None.
