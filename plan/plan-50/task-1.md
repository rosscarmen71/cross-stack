# Sub-plan: The cross-survey skill

**plan-id:** 50  ·  **task-id:** 50.1  ·  **Date:** 2026-12-11  ·  **Status:** in progress


**depends-on:** none (plan 49 and the edit-tool plan must be done in main first; see the plan's Depends-on Plans)

**After this you can:** type `/cross-survey` and generate, change, add a question to, combine and save a survey, as demo 01 and the trees show.


## Goal
Write `skills/cross-survey/SKILL.md` and its five playbooks, `generate`, `change`, `add-question`, `combine` and `save`, so the skill does what the plan's demos show.

## Why
- **Why the user wants this:** "It's more a tool for the user than anything else." It opens only when the user asks for it or a map ticket calls for it.
- **Why this result:** surveys are "purely a tool for the user, just an easy way for them to create something to send off to other people".
- **Why this approach:** one file per survey, opened with the edit tool, so the user's own edits and Claude's always land in the same file.


## Out of scope
- `rules/cross-doors.md` and the docs (Task 50.2), and `/cross-map` and the glossary (Task 50.3).
- The three tools that run without Claude (their own plans), and `skills/cross-survey/templates/survey.html`, which stays byte-for-byte unchanged.
- Sending the email, and anything about replies. 🟡 (agreed, but unsure)

## Permissions
- none beyond the plan's



## Final State
`skills/cross-survey/SKILL.md` is a locked door (`disable-model-invocation: true`, with a description that does not say "Use when" or "Use for") that matches each request to one of five written playbooks and holds the rules they share.

### Final Verification
- `plan/plan-50/task-1-demos/01-the-skill.spec.md` (spec): the behaviors of the five jobs, pointing to the approved global demos: slides 1–9 of `plan/plan-50/demos/01-a-day-with-cross-survey.slides.html`, `plan/plan-50/demos/02-how-it-decides.html` and `plan/plan-50/demos/03-private-details.html`.
- Every behavior and rule in `plan/plan-50/demos/01-a-day-with-cross-survey.spec.md`, `02-how-it-decides.spec.md` and `03-private-details.spec.md`, apart from those about `Survey:` tickets and `cross-doors.md`.
- **Non-negotiables:** never a made-up fact or source; never overwrite a saved survey without a yes; no private detail without a yes for it; Claude never sends the email; the template stays byte-for-byte unchanged. **Verify by:** the user's own use.
- No Checks or skill runs: the user's call.



## Current Delta
- `skills/cross-survey/SKILL.md` is empty (0 bytes).
- `skills/cross-survey/playbooks/generate.md`, `change.md`, `add-question.md`, `combine.md` and `save.md` are empty.



## How 
- `SKILL.md` frontmatter: `name: cross-survey`, a description of what it does, `disable-model-invocation: true`. Its first step reads `principle-work-like-a-professional`, as every door does.
- `SKILL.md` holds, once, the rules every job shares: only checked facts (a `/cross-research` offer, one message ending (yes/no), else `[needs a source]`); never a leading question (two in one allowed); words fitted to whoever answers; the opening says how long it takes, with no length warning; private details listed before writing, yes or no for each, else `[left out: private]`; a saved survey asks "Overwrite it, or save the change as a new copy?" every time; it never sends the email; "Survey" means the thing sent out, never the replies. Each playbook points to these rules rather than repeating them.
- `SKILL.md` matches the request to one playbook, and asks when it cannot tell which.
- Surveys are found, named and stored as plan 49 settles. Generate makes the file with plan 49's blank-survey tool and fills in its `SURVEY CONTENT` block. Every survey is opened for the user with the edit tool, and its file is read before any change.
- `generate`: ask exactly three things (who will answer, what the user will decide from the answers, how long it may take them), filling in what a `Survey:` ticket or a named plan already says. A named decision's options become the options to tick, and its background becomes the Background. A topic that is really a fact still gets a survey, whose Background says the fact is not known.
- `change`: apply the request, then list every change (changed, added, deleted) and "Nothing else changed".
- `add-question`: write one question in full (elaboration, background, options to tick, "Why?", follow-ups, sources), put it in place, and say where.
- `combine`: Claude ticks parts with reasons; the user changes the ticks or names parts; Claude offers merges and asks which to keep where two ask the same thing; it adapts the picked questions to the new readers without being asked and lists every change; then the user edits as with `change`.
- `save`: mark the survey's file as sent, with the date sent, never who it went to.

### How out of scope
- Any change to `templates/survey.html`.



## Context
- [map] Map: cross-survey skill: https://github.com/rosscarmen71/cross-stack/issues/156
- [words] "Survey" means the thing sent out, never the replies.
- [what] Anyone can answer a survey: experts, or people who use the user's work.
