## Why
You wanted to see at a glance when each of today's events is and what kind of event it is.
## What you'll see
Before, a real run of `python3 agenda.py`:

```text
Today
  Dentist
  Team lunch
  Piano lesson
```

After, the same command on this branch:

```text
Today
  09:00  Dentist  [red]
  12:30  Team lunch  [green]
  17:00  Piano lesson  [blue]
```
## What changed
| Each line of today's list | Before | After |
|---|---|---|
| Time | not shown | first, such as 09:00 |
| Name | shown | shown, after the time |
| Color | not shown | last, in brackets, such as [red] |
| Dark mode | none | `python3 agenda.py --dark` shows light text on a dark background |
## Try it
1. Run `python3 agenda.py`.
2. Each event shows its time, then its name, then its color in brackets.
3. Run `python3 agenda.py --dark` to see the same list in dark mode, light text on a dark background.

## Risk
Easy to undo: one file of the calendar changed, plus its two quick tests, and nothing else reads the list. Nothing that worked before can break: the names are still shown in the same order.

## Tests
- **Tests in plain words:**
  - **Tested:** each event in today's list shows its time before its name; each event shows its color in brackets after its name
  - **Older tests changed:** none
  - **Not tested:** nothing
  - **Broken on purpose:** the times were left out of the list, and the time test caught it
  - **Builder Tests:** 2 quick tests of the list pass, and both failed before this work

## Choices made for you
- Colors are shown as words in brackets, because the list is plain text and can show no real colors.
