# Old Problems

## When To Use
Run by the Execution Agent whenever a verdict or a builder's report names an old problem, and at `SKILL.md` step 2.5. Another skill, such as `/cross-mode`, may follow the same rules.

## Description
An Old Problem is a Check failure the run did not cause, proven by the judge on the Baseline commit (`agents/cross-judge-chef/AGENT.md`, `## Old problems`). The Baseline commit is the first line of `plan/plan-<id>/verdicts/baseline.md`.

One question decides what happens to it: **does the plan need that part?** A part is a Needed Part when something the plan approved cannot be shown working while it is broken, or when a Task changes files in it. The judge answers, with one line why. When it is unclear, the answer is yes.

| What went wrong | The plan needs that part | It doesn't |
|---|---|---|
| The project already had a bug (`old bug`) | The plan waits for it | Not checked |
| The Check itself is bad (`bad Check`) | The plan waits for it | Not checked |
| Something outside stops the Check (`can't run`) | The plan waits for it | Not checked |
| Still not passing at the end | The plan isn't finished. No Plan PR | It doesn't hold the plan up. The Plan PR says first what wasn't checked, and why |

## Steps

### At The Start

`SKILL.md` step 2.5, after `baseline.md` is saved and before the queue is made.

1. **Pick the Checks.** Take every Check whose `Kind` is `existing` and whose `Result` is `fail` in `baseline.md`. Leave out `guard` and `new` Checks, and every Check of a plan that is not finished yet (its plan label in the Coverage Map, or its folder `test/plan_<n>/`, and that plan's status). With none left, start no judge and write no `old-problems.md`.
2. **Start a fresh judge** (`cross-judge-chef`), on the judge model in the Run Settings, briefed `old problems at the start`, with the goal, the project root, the Baseline commit, the plan paths, the Coverage Map and the list of Checks. (`principle-fix-root-causes`)
3. **Save its verdict** as `plan/plan-<id>/verdicts/old-problems-start.md`.
4. **Write the log**, one line per old problem in its `Old problems` line, as "The Log" says, before you write the queue file. A failure the judge marked `old: no` at the start is a Check that also fails on the Baseline commit for a reason it could not prove: treat it as `needed: yes`.
5. **Act on each** as "What Happens To Each" says.

### The Log

`plan/plan-<id>/old-problems.md` lists every old problem of the run. Only the Execution Agent writes it, and it is committed with `verdicts/` at wrap-up (`./shipping.md` step 1.0). One line each, numbered `O1`, `O2`, … in the order written, only ever added to, except its last field, which is updated:

```md
- O<n> · <date> · <kind> · needed: <yes | no> · <the Checks> · <the cause or the outside reason> · <fix E<n> | repair E<n> | ticket <link> | asked Q<k> | told Q<k> | not checked> · <open | fixed | repaired | ticket made | answered | not checked>
```

For example:

```md
- O1 · 2026-12-09 · old bug · needed: no · a profile photo uploads · src/upload.js:31 · not checked · not checked
```

Failures with the same cause are one line, with every Check they break. A cause already in the log is never added twice: add only the Checks it did not list yet.

### Later

An old problem found at a Task's own verification, at a verification point inside a Task, or at the final verification is added the same way, from the builder's `**Old problems:**` report line or from the verdict, then acted on as "What Happens To Each" says. A cause already in the log is not added again.

### What Happens To Each

* **`needed: no`:** nothing is fixed or repaired in this run. Its last two fields are `not checked · not checked`, and it is listed as Not checked ("Finishing").
* **`needed: yes`:** write a `needs-human` record of kind `your choice` under `## Needs human` in the queue file (`SKILL.md` step 3.2), with the next `Q<k>`: what is broken, the judge's proof, that the plan needs it and why, and a recommendation. Its last two fields are `asked Q<k> · open`, and `answered` once the user answers. Put the record in the ship entry's `waits-for`, so no Plan PR opens before the answer. Every entry that does not need that part keeps building. (`principle-never-block-on-the-human`)

### Finishing

1. **Not finished while a needed part is broken.** The ship entry waits for every old problem with `needed: yes` to be `fixed`, `repaired` or `answered`. Until then there is no Plan PR, as a stuck Task gets no PR.
2. **Never held up by what it doesn't need.** A Task's own verification, or the final verification, whose only failures are old problems with `needed: no` is `pass with old problems`. The Task is merged or opens its PR, and the plan goes on to ship. (`principle-never-block-on-the-human`)
3. **Not checked, first.** Every old problem with `needed: no` that is still not fixed or repaired at the end is one line:

   ```md
   Not checked: <what it checks, in plain words> · <why> · <the ticket link, or what you could do>
   ```

   These lines, in the order of `old-problems.md`, are the first lines of the Plan PR's `## Bad news` (`./shipping.md`), the first thing after the goal in the run's report (`SKILL.md` step 4.4), followed there by every line of `old-problems.md`, and, when a Task's own verification passed with one, lines of that Task PR's `## Bad news`, after any `Major change made without you:` line.
