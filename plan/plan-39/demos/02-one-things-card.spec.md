# Spec: One thing's card

What `02-one-things-card.html` shows, in full: the card for one approved thing, in each state, drawn with this project's real Checks where one is in that state today. 🟡 The card is an unsure yes from [What does the picture of the layer look like?](https://github.com/rosscarmen71/cross-stack/issues/42), shown again here for the user to look at.

## Behaviors

- **Given** the user clicks one thing in the Layer View, **when** its card opens, **then** it shows, top to bottom: the sign with its word, the part and the labels; the requirement as its heading; one sentence on what is wrong (or "It was checked and does what you approved."); **You approved** beside **What it does now**; **This Check catches** beside **It misses**; and a closed **More**.
- **Given** a ✗ Broken thing, **when** its card opens, **then** the sentence is the first line of the Check's failure message, and **What it does now** is the "found …" part of it.
- **Given** a ? Don't know thing whose Check couldn't run, **when** its card opens, **then** the sentence starts "It stopped before checking anything:" and says why in plain words, such as "the file it reads, plan/plan-3/task-1-demos/01-test-decision-tree.html, is missing", and **What it does now** says "Not known: the Check stopped before it could look."
- **Given** a ? Don't know thing with no Check, **when** its card opens, **then** the sentence starts "Nothing checks this:" with the reason from the Coverage Map's `Not tested` table, and **More** shows no Check, no run command and no Evidence.
- **Given** a ? Don't know thing whose Check can't be trusted, **when** its card opens, **then** the sentence says its two results, such as "It passed once and failed once in the same run, so its result can't be trusted. It is being repaired."
- **Given** a ◉ Needs your eye thing, **when** its card opens, **then** the sentence says only the user can judge it and how to answer ("Look at it, then say yes or no in the chat."), and the card shows the picture the Check saved.
- **Given** the Check's docstring had no `Catches:` and `Misses:` lines, **when** the card opens, **then** both boxes say "Not written down for this Check yet."
- **Given** the user opens **More**, **when** it unfolds, **then** it shows the Check's history from its Coverage Map (date, what happened, by, why), the Check's id, its run command, its Evidence folder, the raw result, and when it last ran on which commit.
- **Given** a card is open, **when** the user presses Escape, clicks Close or clicks outside it, **then** it closes and the page is where it was.

## Rules

- The card's words above **More** are plain words. Code names appear only under **More**.
- **You approved** is the Coverage Map's `Requires today`, word for word.
- The one sentence is never longer than 200 characters.
- **More** is the only folded part, and only on the local page. Nothing is folded in a PR.

## Examples

| Input | Expected output |
|-------|-----------------|
| The real Check in `cross-plan` that crashed with `KeyError: 'h1'` | ? Don't know · "It stopped before checking anything: KeyError: 'h1'." |
| The real Check that expects the deleted `plan/plan-3/task-1-demos/02-test-behavior-tree.html` | ✗ Broken · "Expected the sample it checks, plan/plan-3/…, to exist, and found it missing: it was deleted on 2026-12-08." |
| The old map's "works in current Safari on macOS" | ◉ Needs your eye · "Only you can judge this one." |
| The old map's "worked example 1 … needs a live run" | ? Don't know · "Nothing checks this: which Output Types a model infers … needs a live run …" |
| A real passing Check in `cross-prototype` | ✓ Works · "It was checked and does what you approved." with its catches and misses written as a new Check would |

## Not shown in the demo

- The "can't be trusted" card is made up, and marked so on the page: no Check in this project changes its result today. Every other card is a real Check, a real `uncovered` row, or a real proof-run Check that has not run.
- The filled-in catches and misses on the ✓ Works card are written for the demo, to show what a new Check gives. Today's Checks have none.
- The history rows dated "when plan 33 is built" are the rows plan 33 will add.
