## Why
Some work on the agenda.

## Choices made for you
- Kept the order of the events as it was.

## What changed
I started by reading the agenda file and the plan, then thought about whether the list should change, and tried a few things. First I gave the Dentist a few extra details, then I went back and did the same for the lunch and for the piano lesson, and after that I looked at how the lines are printed and changed that too, and then I ran it a few times to see how it looked, and changed the spacing twice, and in the end left it with two spaces. I also had a look at whether anything else should change and decided not for now.

## Try it
Run `python3 agenda.py` and compare.

## Risk
Probably fine.

## What you'll see
Somewhere further down the output is different. Before:

```text
Today
  Dentist
  Team lunch
  Piano lesson
```

After:

```text
Today
  09:00  Dentist  [red]
  12:30  Team lunch  [green]
  17:00  Piano lesson  [blue]
```

## Tests
- **Tests in plain words:**
  - **Tested:** each event in today's list shows its time before its name; each event shows its color in brackets after its name
  - **Older tests changed:** none
  - **Not tested:** nothing
  - **Broken on purpose:** the times were left out of the list, and the time test caught it
  - **Builder Tests:** 2 quick tests of the list pass, and both failed before this work
