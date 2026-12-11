# Ticket formats

Each block below is one piece of text that a ticket holds. `../trackers/` says where each piece goes.

## The ticket's text

The question, then the user's words in full and what was going on when they said them. Leave the last two out when the user has said nothing about this ticket yet. The name, the type, what it waits for and whether it is taken are stored separately.

```markdown
## Question

<the one decision, fact or piece of work this ticket settles, stated exactly>

## What the user said, in full

<their whole message, word for word, in the order it was said. One block per message.>

**Dictation guesses:** <"<words as said>" probably means "<what was meant>", for each, or leave this line out>
**Summary:** <optional, a few lines. It never replaces the words above.>

## What was going on

<what was being asked or worked on when they said it, and which other tickets got the same message>
```

## The user's words, when they are said after the ticket is made

A comment of its own: the `## What the user said, in full` and `## What was going on` blocks above. Never add them to the ticket's text.

## Notes, when a chat stops before the ticket closes

```markdown
## Notes

<what was settled, what is still open, the user's reasons, and links to anything made. Their words go in full in their own comment, never only here.>
```

## The answer, when it closes

```markdown
## Answer

<the full answer, in the user's terms. Words they gave it in that are not on the ticket yet go above it, in full, as `## What the user said, in full`.>

**Relied on:** <[ticket name](link) of every earlier decision or fact this answer depends on, or "nothing">
**Files:** <links to the files it made, or "none". When it added to the map's PR: [<PR title>](<PR link>), and each file at the commit>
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
