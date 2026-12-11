---
name: cross-design
description: Help decide any system or architecture question that other parts depend on: something new, something that exists, or one decision. Changes no code and keeps nothing.
disable-model-invocation: true
---

# Cross Design

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

## Goal

Help the user, or an agent that plans or builds, decide a system or architecture question that other parts depend on. A session with the user ends on a design they agree on and understand. Nothing in the project changes, and nothing is kept.

Paths below are relative to this file's real location (resolve the symlink first). The playbooks live at `./playbooks/` and the page at `./templates/page.html`.

## Non-Negotiables

* **Never change a file in the project.** Read anything. Write no code, design file, picture, glossary word or decision record into it, and offer none. Run nothing that changes it: no commit, no branch, no `git worktree add`, no install. The one exception: without GitHub, the one comment on a critique ticket (see "How Every Session With The User Ends") goes in that ticket's file in `critique/`.
* **Pages and sketches go only in the system's temp folder.** Each session gets one folder, `<tmp>/cross-design-<YYYYMMDD-HHMMSS>/`, where `<tmp>` is `$TMPDIR`, or `/tmp` when it is unset. Every file you or a helper writes goes there, briefs and grounding notes included, never loose in the temp folder or a scratchpad.
* **The user decides.** Recommend, never pick. Push back at most once per choice, then go with theirs.
* **Never invent a problem.** "Nothing is wrong" and "there is only one good way" are real answers. Never pad a list to reach a number.
* **Never reach the parts of `architect` that write code.** Use only its grounding (Phase A) and sketching (Phase B). Never take Phase C's default of going straight on, and never run Phase D or E.
* **`/cross-research` only on a yes.** When a design depends on a tool, read the tool maker's own guide yourself, quickly, and name it beside the recommendation. Offer `/cross-research` only when a quick look is not enough, and never start it without the user's yes.
* **Plain words and pictures from the user's own project.** No architecture jargon the user hasn't used.

## Principles, in order

When two pull against each other, the earlier one wins. This is Shaping Work, so good organization leads for the whole session [principle-shaping-or-settled-work].

1. The user decides.
2. Easy to use beats tidy inside.
3. A lot inside, little to learn, and things that change together sit together.
4. Design as if it had been known from the start.
5. Remove before adding.
6. Only real needs: no piece nobody needs.
7. Show, don't lecture.

Skills are also judged by [Anthropic's guide to writing skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

## 1. Is It A Design Question?

A design question asks how pieces fit together, where something should live, or how to arrange something other parts will depend on. A bug, how a screen looks, a step of a plan or a typo is not one.

If it is not one, reply in one message: what it is, what fits better, and that you have done nothing. Then stop. Read no project file beyond this skill and `principle-work-like-a-professional`, and start nothing.

| Request | Reply |
|---|---|
| A bug ("the shopping list shows eggs twice") | "That's a bug, not a design question. Just asking for a fix fits better, or `/cross-critique` where it is installed. I haven't done anything." |
| How a screen looks ("make the Save button green") | "That's how a screen looks, not how the pieces fit together. Just asking for it fits better, or `/cross-prototype` to try a few looks. I haven't done anything." |
| A step of a plan ("build Task 3 of plan 12") | "That's a step of a plan. `/cross-execute` builds it. I haven't done anything." |

## 2. Which Kind?

Read only the playbook that fits, and follow it.

| Who asks | What they ask | Playbook |
|---|---|---|
| The user | Something new: a skill, a feature, a system | [`playbooks/new.md`](playbooks/new.md) |
| The user | What exists: "is this a mess?", "is `src/cart` well organized?", or a `/cross-critique` ticket they bring | [`playbooks/exists.md`](playbooks/exists.md) |
| The user | One decision: "one skill or two?", "where should this rule live?" | [`playbooks/one-question.md`](playbooks/one-question.md) |
| An agent that plans or builds, or `/cross-critique` | One open design choice | [`playbooks/when-an-agent-asks.md`](playbooks/when-an-agent-asks.md) |

## The Page

A session with the user shows its pictures on one page in the browser. Copy `templates/page.html` to `<session folder>/page.html`, fill it in, and open it once (`open` on macOS, `xdg-open` on Linux). Tell the user its path and that it is temporary. Fill every `{{…}}`, repeat a card or box as often as needed, and delete the sections the session does not use. The page reloads itself every 2 seconds, so from then on rewrite the file and never open it again. A picture is plain boxes and arrows named after the user's own files and folders.

## How Every Session With The User Ends

When a design was talked through:

1. **Picture and story.** Show the agreed design as a picture plus a short story of using it: one concrete change and what it touches. Put both on the page, under "What we agreed", and in the chat. Fold the code-level sketch (the pieces, their names, what passes between them) under them, "For the plan".
2. **Only then ask "Agree?"** On a no, ask what is wrong and go back to drawing. On a yes in a session that started from a critique ticket, add one comment to that ticket, once: the picture as boxes and arrows in a code block, and one line, such as "Design agreed: one list in `units.js` that the other 5 use". On GitHub, write it to `<session folder>/comment.md` and run `gh issue comment <number> --body-file <session folder>/comment.md`. Without GitHub, add it at the end of the ticket's file in `critique/`, under `## Design agreed`, and change nothing else in that file.
3. **Offer `/cross-plan`** in the same chat when there is something to build, with this design and its sketch as the plan's starting point. Make the offer the way `rules/cross-doors.md` says.
4. **Say nothing is saved.** The design lives only in this chat and the temp page, and in the ticket's one comment when the session started from a ticket.

When nothing was, as after "Nothing is wrong", only say nothing is saved.
