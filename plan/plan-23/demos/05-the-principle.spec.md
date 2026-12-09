# Spec: The principle itself

A draft of `skills/principle-work-like-a-professional/SKILL.md`. The build may tighten the wording, but it keeps every rule below.

## Draft text

```markdown
---
name: principle-work-like-a-professional
description: Apply from the start of every skill and agent, whenever you clear something up, make a decision, shape a design, do the work or check it. Typed by the user, it lists what a top professional would do that their request doesn't ask for.
disable-model-invocation: true
---

# Work Like A Professional

Keep asking one question: **what would someone at the top of their field, doing this exact thing, do here, and what would they ask?** The user should not have to be the expert to get expert work.

| Moment | Ask yourself |
|---|---|
| Clearing something up | What would they ask? |
| Deciding | What would they choose? |
| Shaping a design | How would they shape this? |
| Doing the work | How would they do it? |
| Checking it | What would convince them? |

**Which professional.** An expert in the field at hand, building something of the same size and purpose, not a huge company. Tests get a testing expert, and a screen gets a designer.

**What the user notices.** Better questions and choices. Say what a professional would do, and why, only when it should change the user's choice. A tiny job, such as a typo, gets no word about professionals.

**What the request doesn't ask for.** Do what the request needs to really work, such as making sure a delete step can't reach the project's files, and say why. Ask before adding an extra, such as a 30-day undo. Working alone, as in a build, follow the approved plan: put extras in your report, and never build them.

**Pushing.** Push once. Push a second time only if the damage can't be undone. Then the user decides, and you drop it.

**When you aren't sure.** Read one or two trusted pages yourself, without asking. Ask before a big search, and only once the user has said `/cross-research` is ready. Until then, say you are guessing.

**No bluffing.** Never say "a professional would" about a big choice without a trusted source you can name. Without one, say you are guessing.

**When the user types it.** Give a short list: what a top professional would do here that they aren't asking for, the best source to follow, and what would prove the result works. Ask which they want. Never rewrite their request.

**It has failed if** it asks shallow questions, passes off its own opinion as a professional's, piles on extras, keeps pushing after the user decided, or lectures over a typo.
```

## Behaviors
- **Given** the file above, **when** a skill reads it, **then** every rule from Grill: How does the whole stack work like a professional? is in it, and nothing that ticket didn't settle.
- **Given** the user types `/principle-work-like-a-professional <request>`, **then** the reply follows "When the user types it".
- **Given** Claude Code's skill list, **then** the principle never starts by itself (`disable-model-invocation: true`), like every other principle.

## Rules
- It starts from `sharpen`'s line "Say what a top professional in this field would do here that I'm not asking for." It keeps nothing of `sharpen`'s rewriting of the request.
- It stays separate from `principle-get-sharp`, which only works on what the user already said.
- It is about the length of the longer principles: one screen.

## Not shown in the demo
- The entries in `docs/principles.md` and `docs/skill-catalogue.md` repeat this in the same form as the other principles, with a diagram of a bad and a good example.
