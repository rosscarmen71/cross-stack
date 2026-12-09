# Spec: /cross-mode's PRs, kind by kind

The full text behind `04-its-prs.html`. Every Job PR `/cross-mode` opens follows `skills/job-pr/SKILL.md` (plan 43, Part A of its demo 01 spec): plan 36's nine parts in their order, every part open, a part with nothing to say left out, `## Why` opening with `You asked: "<words>".`, and the last line `<sub>Opened by /cross-mode, with no plan. Only you can merge it.</sub>`. This spec adds only what each kind holds that is special. It becomes the section `## Its Job PR` of `skills/cross-mode/SKILL.md`.

🟡 The samples in [Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70) were first ideas and none was approved. This look was picked on the user's yes in advance, and stays 🟡 until the user has looked at it.

## Behaviors

- **Given** a finished job that changes the project, **when** its PR is written, **then** it holds the parts of its kind below, in plan 36's order, and nothing the kind leaves out.
- **Given** a bug the user reported, **when** its PR is written, **then** `## Why` gives the cause in one or two sentences after the user's words, and `## Tests` quotes the repro failing before the fix and passing after it.
- **Given** a second bug found during a job, **when** the first PR is open, **then** the second bug's fix is its own Job PR, from a Job Branch stacked on the first if it needs the first's change and from main otherwise, whose `## Bad news` starts with "**You didn't ask for this.** I found it while <the first job>. Close this PR if you don't want it", and no ticket is made.
- **Given** a job from a `/cross-critique` ticket on GitHub, **when** its PR is written, **then** `## Why` says `Closes #<n>` with the ticket's title, so merging it closes the ticket.
- **Given** a job from a `/cross-critique` ticket in a `critique/` file, **when** its PR is written, **then** `## Why` names the file; if the file is on the default branch, the PR changes its first line to `Status: closed`; otherwise the chat changes that line in the user's folder once the PR is merged, and says so.
- **Given** a small change (one sensible place, nothing else depending on it), **when** its PR is written, **then** it has only `## Why`, `## What you'll see` (before and after), `## Risk` and `## Choices made for you`, as the ticket 70 sample said.
- **Given** something slow, **when** its PR is written, **then** `## What you'll see` holds one number before and after, with its unit, measured the same way (same machine, same data, the median of the same number of runs), vetted with `benchmark-checklist`.
- **Given** a tidy-up, **when** its PR is written, **then** `## What you'll see` is "Nothing changes for you.", `## What changed` shows what got simpler as counts before and after (files, branches, layers or lines), and `## Tests` names the pin that proved it works the same.
- **Given** a change to a skill, **when** its PR is written, **then** `## What you'll see` shows what the user gets from the skill, before and after, as two quoted blocks from two real runs on the same request.
- **Given** a repaired test, **when** its PR is written, **then** `## Why` says why the test, not the app, was wrong; `## Tests` gives the runs before and after, that it still fails when the thing it tests is broken on purpose, and the Check Review's verdict `ok`.
- **Given** a `/correct` fix, **when** its PR is written, **then** `## Why` says "This is one of <n>. **You can refuse this one and keep the others.**", names the mistake in plain words and links each time it happened (commits or PRs), and `## Tests` says the guard failed on the code before one of those fixes and passes now, as a fresh agent checked.

## Rules

1. **Title.** As `job-pr` rule 5: `fix` for a bug, a slow thing and a broken app found by a test; `feat` for a change or something new; `refactor` for a tidy-up; `test` for a repaired test; `chore` for a `/correct` guard that is a lint rule or a setting, `test` when it is a test, `refactor` when it is a change of structure; `docs` for a change to only words. The scope is the part of the project, and the subject is plain words with no file or function names.
2. **Every claim carries its label** in the same sentence: measured, worked out or guessed (rule 7 of `01-a-day-with-cross-mode.spec.md`).
3. **Picture first.** When there is a screen, `## What you'll see` uses screenshots of the real app (plan 36's rule 13); for a command, two quoted blocks of real output.
4. **The PR text** is written with `technical-writing` and then `unslop`, as pstack's "Opening a PR" says, and no part is folded.
5. **No other PR shapes.** A kind not listed here (such as a job `figure-it-out` designed) uses `job-pr`'s parts as they are.

## Examples

| Kind | Title | Special parts |
|---|---|---|
| Bug you reported | `fix(shopping-list): show each ingredient once` | cause in Why; failing then passing in Tests |
| Bug found on the way | `fix(shopping-list): treat "Eggs" and "eggs" as one` | "You didn't ask for this" first in Bad news; "Merge #21 first" when stacked |
| Critique ticket | `fix(shopping-list): reject a negative amount instead of crashing` | `Closes #31` in Why |
| Small change | `feat(editor): make the Save button green` | only Why, What you'll see, Risk, Choices made for you |
| Something new | `feat(recipes): share a recipe with a link` | the user's answer to the one question in Why; small choices listed |
| Slow thing | `fix(search): answer in under a second with 5,000 recipes` | one number, before → after |
| Tidying | `refactor(storage): one file for saving and loading recipes` | "Nothing changes for you"; counts before and after |
| A skill | `fix(cross-plan): number demos from 01 in every folder` | two quoted real runs |
| Repaired test | `test(search): stop test_search depending on result order` | why the test was wrong; runs before and after; Check Review ok |
| `/correct`'s fix | `chore(units): stop converting units outside convert()` | "one of 2, refuse this one and keep the other"; links to each time |

## Not shown in the demo

- The project, the numbers, commit hashes and PR numbers are made up.
- GitHub's own look is drawn only to help judge the description.
- Plan 38's first lines (`> **Being updated** …`) and `## Changed since it was opened` apply as `job-pr` says, and are not drawn.
- The fresh checker, the PR Review and the Check Review happen before GitHub shows anything.
