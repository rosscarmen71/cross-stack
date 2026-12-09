---
status: accepted
---

# Results that vary are judged on their qualities, by two Judges on different models

A skill gives a different result every time, so there is no right answer to compare it with. It is run on 3 different requests, and all 3 results must have every quality on a `Quality List` taken from the approved plan. A script checks what it can. The judgment calls go to two fresh `Judges` on different models, who answer line by line with proof. We chose this because the user wants a reasonable outcome and not a predetermined one, and because it is how pstack judges results in `arena` and its [Eval playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md).

## Considered Options

- **Compare with the demo.** Easy to automate, but it fails good results that merely look different.
- **3 runs for every `Check`.** 12 `Checks` would need 36 runs. All of them read the same 3 saved results instead.
- **One `Judge`, quizzed first with a good and a bad example.** Cheaper, but a bad example made on purpose is often too easy to spot.

## Consequences

- The requests are a normal one, a hard one, and one where the skill should hold back. If one fails, the skill is fixed, and that request must pass 3 times in a row.
- The results are reused until the skill, or something it uses, changes. The plan says how many runs it needs.
- The skill is not told that it is being tested and never sees the `Quality List`. The `Judges` do not know which model made a result.
- When the `Judges` disagree, the proof decides. If it cannot, the list is unclear, and the user is asked through `needs-human`. So is anything a `Judge` cannot tell.
- The user reads every new set of results beside the verdicts when they approve a build. If they disagree with the `Judges`, the list is corrected first, then the skill.
- Three runs do not prove that a skill always works. A problem that shows up 1 time in 10 will usually be missed.
