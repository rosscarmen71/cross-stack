# Sub-plan: The three rules

**plan-id:** 24  ·  **task-id:** 24.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none


## Goal
Write the three shared rules as principles, with the text the user approved, and list them in the skill guide.

## Why
- **Why the user wants this:** honest checking is the user's first reason for using agents at all, ahead of better work, speed and usage. Big jobs lost quality when one agent did them alone, and the user wants helpers used "to their maximum reasonable capacity", never just because they can be. Deep modules are "the architecture to keep a codebase in for good", and the user plans and designs so much up front so that a run can then mostly work by itself.
- **Why this result:** the rules decide what every agent does at the steps that point to them, so the user approved them word for word.
- **Why this approach:** each rule is written once and pointed to, never copied into a skill.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Every pointer from a skill to the rules, and `docs/principles.md`. That is Task 24.2.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions: no extra rules.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
The three principle files exist with the approved text, and the skill guide lists them. No skill names them yet.

### Final Verification
- `plan/plan-24/task-1-demos/01-the-rule-files.slides.html` (+ `.spec.md`). The three rules word for word, and what done looks like for this Task. Made with the slides playbook.
- Each of the three `SKILL.md` files is identical to its text in `Other Specs` below. (Must-have 1)
- `docs/skill-catalogue.md` says "Eight are mine" and has one row for each rule, in the same table as `principle-decompose-tasks`, in name order. No other line of it changes. (Must-have 2)
- When `rules/cross-doors.md` exists, each rule is listed there as a part, and `test/test_doors.py` passes.
- The close calls in `plan/plan-24/demos/03-close-calls.html` land on the agreed side when a fresh agent gets only the rule and the case. (Must-have 5)

## Current Delta
- None of the three `skills/principle-*/` folders exists.
- `docs/skill-catalogue.md` says "Five are mine" and lists none of the three.

## How 
- Each file has frontmatter with `name`, `description` and `disable-model-invocation: true`, then the text, exactly as in `Other Specs`.
- Rows in `docs/skill-catalogue.md`:
  - `principle-maker-never-has-the-last-word` | Something you made is about to be called done, or a test is about to change: a fresh agent decides that it works.
  - `principle-shaping-or-settled-work` | Deciding how to arrange or change something: good organization leads while the shape is open, less is more once it's settled.
  - `principle-use-helpers-on-purpose` | About to start a helper or do a big job alone: only when it makes the result clearly better.

### How out of scope
- Changing any decision record or `GLOSSARY.md`. The rules only cite them.

## Context
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [order] Plan 24 is built once plan 22 (The pstack skills) is in main.
- [doors] If plan 21 is in main first, each new principle is also listed as a part in `rules/cross-doors.md`.

## Other Specs
- `skills/principle-shaping-or-settled-work/SKILL.md`, word for word:

````markdown
---
name: principle-shaping-or-settled-work
description: Apply at a step that names it, before deciding how to arrange or change code or skills. Says whether good organization leads (Shaping Work) or the smallest change does (Settled Work), and what a build may repair by itself.
disable-model-invocation: true
---

# Shaping or Settled Work

Two good instincts pull against each other. Deep modules: pieces that do a lot but are easy to use, things that change together kept in one place, and tests where pieces meet. Less is more: the smallest change that really solves it, with nothing extra. The kind of work decides which one leads.

```
             What are you doing right now?
                          │
        ┌─────────────────┴──────────────────┐
        ▼                                    ▼
  SHAPING WORK                       SETTLED WORK
  · making something new             · fixing a bug
  · designing or organizing          · building a design that
  · "what's the best                   is already worked out
     architecture?"                  · a quick implementation
        │                                    │
        ▼                                    ▼
  Good organization leads            Less is more
```

## Which one are you in?

Is there more than one sensible way to arrange the pieces, and will other parts depend on the choice? If yes, it is Shaping Work. If not, it is Settled Work. Being new is not enough: "let `show-plan` hide finished plans" has one sensible place, so it just gets done.

## Shaping Work: good organization leads

- Show the better-organized way first, and recommend it. The user always chooses. A choice made once is never a standing rule, so ask again next time.
- Look first for a design that is both tidy inside and easy to use. If there is none, show both with what each costs, and recommend the one that is easier to use.
- Tidy only what the user asked about. Mention other mess in one line.
- Question an earlier decision record only when its reason is gone, and say what changed.
- Skills are judged by [Anthropic's guide to writing skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) as well: concise, a short main file, details opened only when needed, and links one step deep.

## Settled Work: less is more

- Make the smallest change that really solves it. Reorganize nothing the user did not agree to, and report any mess you find.
- If the design caused a bug, the fix still stays small. Say so, and offer a redesign, which starts only on a yes.
- Bigger tidying the user agreed to is a Task of its own, and goes first.

## When a design does not work during a build

| What is in the way | What the build does |
|---|---|
| Something the plan specifies, or something that works today and that the plan does not say to change | It is fixed. Find another way that keeps it, and ask only if you can prove there is none |
| Not fixed, and a `Major Change` | `Hands-on`: ask, and keep building the rest. `Hands-off`: go ahead, and make it the first thing the user reads |
| Not fixed, and not major | Go ahead, and say so in the PR |

A `Major Change` is hard to go back on, or would surprise the user when there was a real alternative. The number of files does not matter. Example: a plan adds colors to a calendar that starts on Monday. The build cannot switch it to Sunday, even if the plan never mentions Monday. How the colors are saved is major. Which file some code goes in is not.

What the plan puts out of scope or forbids is fixed too. A Task's file list is not, because the user does not choose it. In both modes, ask before anything that cannot be undone.

Why: decision records 0026 and 0040.
````

- `skills/principle-use-helpers-on-purpose/SKILL.md`, word for word:

````markdown
---
name: principle-use-helpers-on-purpose
description: Apply at a step that names it, before starting a helper agent or doing a big piece of work alone. Says when a helper makes the result clearly better, how to split work, and what passes down and comes back.
disable-model-invocation: true
---

# Use Helpers on Purpose

Start a helper every time it would make the result clearly better, even if it costs more. Never start one just because you can. Honest checking comes first, then better work. Speed and saving usage come last.

## When to use one

- **Making:** do it yourself, unless you can name what a helper would make better.
- **Looking up:** hand off big searches. Do quick ones yourself.
- **Splitting a job:** only into separate parts that share no files and whose shared choices are already made. It takes 3 or more parts of real work, or 2 big ones. Otherwise one agent does it all.
- **Helpers of helpers:** allowed, by the same test. Hand down pieces of your job, never the whole of it. You stay responsible for the result.
- **A long job that can't be split:** a fresh agent takes over only when you are running out of room, right after a step that passed its check.

## Handing work over

- **Going down:** the goal and why, the files it may change, the rules, what has been tried, and what to send back.
- **Coming back:** what is done, what isn't, and any surprises. Look at the real result, not only the report. Pass undone work up until someone does it or the user hears about it.
- **Rules and blocks** you are under apply to every helper below you. Only checkers differ, because they have to see the tests.

## Limits

There are no limits of our own. 3 to 5 helpers for one agent is advice, and Claude Code's own limits are the safety net. If one is hit, do the piece yourself. A check waits for a place and is never skipped.

Why: decision record 0029.
````

- `skills/principle-maker-never-has-the-last-word/SKILL.md`, word for word:

````markdown
---
name: principle-maker-never-has-the-last-word
description: Apply at a step that names it, when something you made is about to be called done, or a test is about to change. A fresh agent decides that it works, looks for cheating, and reviews every changed test.
disable-model-invocation: true
---

# The Maker Never Has the Last Word

The agent that made something never decides that it works. A fresh agent does, without hearing the maker's reasons. Agents go easy on their own work, and telling them not to cheat barely helps.

## Who checks what

- **Anything else that was made or changed:** one fresh agent.
- **A change to nothing but wording,** such as a typo: no check. Changing what a skill tells an agent to do is never only wording, because the skill then acts differently.
- **What the user judges themselves,** such as a plan or a prototype: the user has the last word. Only make sure they open it first.

## When every test passes

The checker still looks for cheating, because work can be fitted to a test without the test being touched. It reads the new work next to what was asked for, tries something the tests did not, and proves a cheat by running something. A proven cheat fails the work. A suspicion it cannot prove is one line of notes, never a failure.

## When a test changes

A second fresh agent reviews every changed test before anyone relies on it. It asks: did the plan ask for this, or is it a repair that still demands the same thing? Does it check less? Does it still fail when the code is broken on purpose? If it says no, the change is undone and another agent redoes it.

The maker may read tests and add new ones, but never change existing ones.

## When a fix fails

A fresh agent takes over, with a list of what was tried, and must try something different.

No single check catches everything, which is why several are used together.

Why: decision record 0028.
````
