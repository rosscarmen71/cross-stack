# Spec: What a cross-map map looks like on disk

## Behaviors
- **Given** a charting session has just finished, **when** you open the map file, **then** it has the sections Destination, Notes, Decisions so far, Not yet specified and Out of scope, in that order, and Decisions so far is empty.
- **Given** a map file, **when** you read its open tickets, **then** each one appears by name with its type, its status and the names of the tickets that block it, and none appears by number alone.
- **Given** a ticket is closed, **when** you open the map file, **then** Decisions so far has one line for it: the ticket's name as a link, then a one-line gist of the answer, and the full answer lives only in the ticket file.
- **Given** a decision is reopened, **when** you open the map file, **then** its line in Decisions so far is marked reopened and every ticket that depended on it is marked "needs a re-check".
- **Given** a ticket file, **when** you open it, **then** it has its type, its status, the tickets that block it, the question, and once closed the answer with links to any findings, prototype variants, ADRs or checklists it produced.

## Rules
- A map is one folder, `plan/map-<id>/`: `map.md`, one file per ticket in `tickets/<nn>-<slug>.md`, and `assets/` for prototype variants, checklists and saved lists.
- A ticket's status lives only in its ticket file. The ticket list in `map.md` is rebuilt from the ticket files and always agrees with them.
- The map is an index, not a store: a decision is written in full only in its ticket file, and the map holds a one-line gist with a link.
- Ticket statuses are exactly: takeable, claimed, blocked, running (research in the background), closed, reopened.
- The map file is readable on its own in any Markdown viewer, and renders in the Plan View.
- Tickets are referred to by name in everything you read.
- Nothing is deleted: closed tickets, the old answers of reopened decisions and unpicked prototype variants are kept.

## Examples
| Input | Expected output |
|-------|-----------------|
| The verification-layer map after three tickets have closed | The map file below |
| The prototype ticket "How should Area folders look in the Layer View?" while it is being worked | The ticket file below |

Sample map file, `plan/map-<id>/map.md`:

```markdown
# Map: Verification Layer redesign

**Status:** in progress

## Destination
Approved /cross-plan plans for the Verification Layer redesign: Checks graduate when their plan is done, live in Area folders, and stop pinning exact wording.

## Notes
Domain: `test/` and `skills/cross-verification/`. Every session reads GLOSSARY.md.

## Decisions so far
- [How do other teams retire acceptance tests after delivery?](tickets/01-retire-acceptance-tests.md): keep them, and move them into feature areas when the work is done.
- [What happens to run-scoped guards when a plan is done?](tickets/02-run-scoped-guards.md): they are deleted, not skipped.
- [Count the Checks that pin exact wording](tickets/03-count-wording-checks.md): 61 of 241 Checks; list saved.

## Open tickets
- [How should Area folders look in the Layer View?](tickets/04-area-folders-view.md) · prototype · claimed
- [Which wording Checks guard a rule an agent follows?](tickets/05-wording-checks-rules.md) · grill · takeable
- [Plan the graduation step at plan done](tickets/06-plan-graduation.md) · plan · blocked by: What happens to run-scoped guards when a plan is done?, How should Area folders look in the Layer View?, Which wording Checks guard a rule an agent follows?
- [How do test frameworks tag work-in-progress tests?](tickets/07-wip-tags.md) · research · running

## Not yet specified
- How the Layer View tells graduated Checks from plan Checks.
- Whether old plans' Coverage Maps are archived.

## Out of scope
- Rewriting existing Checks to test at Seams (ADR 0014 keeps them as they are).
```

Sample ticket file, `plan/map-<id>/tickets/04-area-folders-view.md`:

```markdown
# How should Area folders look in the Layer View?

**Type:** prototype · **Status:** claimed
**Blocked by:** [How do other teams retire acceptance tests after delivery?](01-retire-acceptance-tests.md) (closed)

## Question
When Checks move out of `test/plan_N/` into Area folders, how should the Layer View group and show them?

## Answer
(written when the ticket closes: your pick, why, and links to the variants)
```

The sample numbers (61 of 241) are made up for the demo.

## Not shown in the demo
n/a
