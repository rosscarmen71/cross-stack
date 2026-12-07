# Ticket formats

Each block below is one piece of text that a ticket holds. `../trackers/` says where each piece goes.

## The ticket's text

Only the question. The name, the kind, what it waits for and whether it is taken are stored separately.

```markdown
## Question

<the one decision, fact or piece of work this ticket settles, stated exactly>
```

## Notes, when a chat stops before the ticket closes

```markdown
## Notes

<what was settled, what is still open, the user's reasons, and links to anything made>
```

## The answer, when it closes

```markdown
## Answer

<the full answer, in the user's terms>

**Relied on:** <[ticket name](link) of every earlier decision or fact this answer depends on, or "nothing">
**Files:** <links to the files it made, or "none">
```

A reopened ticket gets a second `## Answer` below the first. Never edit or remove the first.

## The reason, when it closes without an answer

```markdown
## Closed without an answer

<past the destination, or no longer matters, and why>
```

## The re-check, on a closed decision that still holds

```markdown
## Still holds

Checked after [<reopened ticket name>](<link>) was decided again.
```
