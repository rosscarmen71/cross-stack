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
