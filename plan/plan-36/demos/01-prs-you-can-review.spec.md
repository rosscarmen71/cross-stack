# Spec: PRs you can review

The full text behind `01-prs-you-can-review.slides.html`.

## Rules

### Which PRs a run makes

1. **One Task is one Task PR.** Every Task in a run opens exactly one PR, from its Task Branch into the Plan Branch, once its own verification passed and the PR review (rule 9) said `ok`. This holds whatever `Task merge approval` says. With `hands-off`, the sub-agent opens the PR and then merges it as today, so GitHub shows it as merged and it stays there to look back at. With `hands-on`, the user merges it. How merging, waiting and comments work after that is [Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87).
2. **The Plan Branch is always pushed** when it is created, if the project has a remote, so Task PRs can go into it.
3. **One last PR, the Plan PR,** goes from the Plan Branch `cross/plan-<id>` into the branch the run started from. Its head stays the Plan Branch, so `tools/plan-waits` (plan 31) finds it.
4. **Entries that are not Tasks get no PR of their own.** A `plan` entry, an unlabeled code entry and the words entry (rule 16) are merged into the Plan Branch as today, and the Plan PR shows them. The one exception is rule 12.
5. **A stuck Task gets no PR** until it works, so a PR always means "this works, do you like it?". Its `## Needs human` record gains `- **Picture:** <a small diagram of where it is stuck: the part, what was expected, what happens>`.
6. **Without a remote, or without `gh`,** no PR is opened. Every description is still written and saved, and the report says the branch is ready locally.
7. **Every description is saved** by the Execution Agent as `plan/plan-<id>/prs/<task id>.md` (the Plan PR as `plan.md`), and replaced when the PR's description changes. Wrap-up commits `prs/` with `verdicts/`.

### What a PR says

8. **Title.** A Task PR is `<task id> <type>(<scope>): <subject>`, such as `7.2 feat(calendar): give events a time and a color`. `type` is `feat`, `fix`, `refactor`, `docs`, `test` or `chore`, from the Task's main change. `scope` is the part of the project. `subject` is plain words a non-programmer could read, with no file or function names, and the whole title is at most 72 characters. The Plan PR is `<plan id> <type>(<scope>): <the plan's title in plain words>`.
9. **The PR review.** Before a PR is opened, and again after every change to its description or code, a fresh judge (`cross-judge-chef`, "Reviewing A PR") reads the description, the diff against the PR's base, the Sub-plan or plan, and its demos. It replies only `ok`, or `send back` with each never-OK rule broken and the line or file that breaks it. The verdict is saved as `plan/plan-<id>/verdicts/pr-<task id>.md`. The builder fixes what was sent back and asks again. Each send-back counts as one fix attempt. The maker of a PR never has the last word on it.
10. **Never OK.** The review sends a PR back if:
    1. the user can't tell what changed within a minute of reading;
    2. it holds something the Sub-plan or plan did not ask for;
    3. it says something works but shows no proof;
    4. it has no before and after;
    5. it uses a word the user would have to look up: code names, jargon, or a glossary term without its meaning in plain words the first time.
11. **The Task PR's description** has these `##` parts in this order. Every part is open, never inside `<details>`, and a part with nothing to say is left out:

    | Part | What it holds |
    |---|---|
    | `## Bad news` | Only if there is any, such as "hard to undo" or "slower than before". Always first |
    | `## Why` | One line: what the user wanted, from the Sub-plan's `Why` |
    | `## What you'll see` | Before and after (rule 13) |
    | `## What changed` | A picture of the change itself, such as the steps with the new one marked |
    | `## Try it` | The exact steps to see it working, from the Sub-plan's `After this you can` |
    | `## Risk` | Whether it is easy to undo, and what could break |
    | `## Tests` | The judge's `Tests in plain words` block, word for word (rule 14) |
    | `## Not included` | What was left out, such as the part a split moved to `<task id>b` |
    | `## Choices made for you` | Each undecided choice from the builder's report, and why |

12. **A fix to something already approved** gets the same layout. If that Task's PR is still open, the fix goes into it: its branch is pushed, its description is updated, and the review runs again. Otherwise it gets a small PR of its own, from `cross/plan-<id>-task-<n>-fix-<m>`, titled `<task id> fix(<scope>): <subject>`, whose `## Why` says which approved Task it repairs and what was wrong. A fix branch of the final verification (`cross/plan-<id>-fix-<attempt>`) is such a PR too, titled with the plan id. When a build may repair something already approved is [Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89). This plan only gives the PR its form.
13. **Before and after.** With a screen, two screenshots of the same view, taken by the builder from the running app before and after its work. For a skill or anything without a screen, what the user gets from it before and after, as two quoted blocks of a real run's output. When nothing changes for the user, `## What you'll see` says so in one line and shows what got simpler instead.
14. **The Tests part comes from the judge.** The judge of a Task's own verification adds to its verdict:

    ```md
    - **Tests in plain words:**
      - **Tested:** <one line per Target Check, in plain words: what a person would see>
      - **Older tests changed:** <each, and why, or "none">
      - **Not tested:** <each `final verification` item no Check covers, and why, or "nothing">
      - **Broken on purpose:** <each Non-negotiable that was broken on purpose, and whether its Check caught it, or "none">
      - **Builder Tests:** <from the verdict's Builder Tests line, in plain words>
    ```

    The builder never sees a Check, so it copies this block into `## Tests` word for word.
15. **Pictures.** A diagram is a Mermaid block or a table in the description itself. An image, such as a screenshot, is committed to `cross/plan-<id>-pictures`, a branch that holds nothing else, and linked by its commit, as `https://github.com/<owner>/<repo>/blob/<commit>/<path>?raw=true`. That branch is never merged and is kept after the plan, so old PRs still show their pictures.

### The tour, and the words

16. **The words entry** replaces plan 26's stopgap. When the plan has a `## New Words And Decisions` section, or a How bullet starting `New words, waiting in this plan`, the run gets one unlabeled entry that writes the glossary entries into `GLOSSARY.md` and the decision records into `docs/adr/`, on the Plan Branch. The final verification waits for it. Its commit is `docs(<plan id>): new words and decisions`.
17. **Record numbers.** The words entry numbers each record after the highest number it finds in `docs/adr/` of: the branch the run started from, freshly fetched, and every other Plan Branch on the remote (`cross/plan-<id>`, with no `-task`, `-fix`, `-p`, `-e` or `-pictures` after the id), whether or not its Plan PR is open yet. Without a remote, the branch the run started from and the local Plan Branches count.
18. **A number that clashes later.** Before the Plan PR is opened, and whenever the Plan Branch takes in the branch the run started from, the run checks whether a number of this plan's records is now used by a different record there. If so, it moves this plan's record to the next free number and updates every link to it, in one commit `docs(<plan id>): renumber decision record <old> to <new>`. The Plan PR says so under `## Changed since you approved`.
19. **The Plan PR is a tour.** Its `##` parts, in order, with the same rules as rule 11: `## Bad news`, `## Why` (the plan's goal in one line), `## The tour` (one picture per Task, each with its Task PR link and one line of what it gave), `## Try all of it`, `## Checked together` (the final verification's result and its `Tests in plain words`), `## Changed since you approved` (every fix, renumbering or change after a Task PR was approved, or left out when there is none), `## New words and decisions` (each glossary entry with its meaning, and each record with its number and one line), `## Risk`, `## Not included`, `## Choices made for you`. It goes through the PR review too.

### Folding test code

20. **Test code is folded shut** in GitHub's changed-files view. When the first layer is built in a project, the Verification Handler adds to `.gitattributes` at the project root one line `<pattern> linguist-generated` for the verification home and one for the Builder Tests Place (plan 35), each only if missing. It never changes another line, and it commits them on the Plan Branch as `chore(<plan id>): fold test code in PRs`. The Task PR's `## Tests` part still says, in words, what every test checks.

### When a Task turns out to be two

21. **A Task that is two things becomes two PRs.** When the builder finds that a Task is really two things, it first checks whether two PRs would give the user anything different from what they approved. If they would, it reports `needs-human` and asks. If not, it splits its Actionable Items into part `a` and part `b`, opens part `a` as PR `<task id>a` once part `a`'s items pass (the Checks of part `b` count as `expected: unfinished work`), and builds part `b` on `cross/plan-<id>-task-<n>b`, started from part `a`'s branch, as PR `<task id>b`. Part `b`'s own verification is the Task's own verification, where nothing is excused. Part `a`'s `## Not included` names part `b`, and the report and `road map evolution` say the Task was split.

## Examples

| Situation | What happens |
|---|---|
| Plan 7, hands-off, three Tasks | Three Task PRs, `7.1`, `7.2`, `7.3`, each opened and merged into `cross/plan-7` right away, then one Plan PR `7 feat(calendar): …` into `main` that the user merges |
| The builder's first description says "now works" with no screenshot | The review replies `send back · 3 · "## What you'll see" has no proof`. The builder adds before and after screenshots, and the review says `ok`. Only then is the PR opened |
| Task 7.3 fails its verification after every fix attempt | No PR. The `## Needs human` record has a picture of where it is stuck |
| Plan 36 has one decision record, `docs/adr/` in `main` ends at 0043, and plan 37's Plan Branch already adds 0044 | The words entry numbers plan 36's record 0045 |
| Plans 36 and 37 run their words entries at the same moment and both take 0044, and plan 37 is merged first | Plan 36's record moves to 0045 in one commit, and its Plan PR says so |
| A project keeps its Checks in `test/` and Builder Tests in `builder-tests/` | `.gitattributes` gains `test/** linguist-generated` and `builder-tests/** linguist-generated`, and test files are folded in every PR's changed files |
| No remote | No PR. Each description is in `plan/plan-<id>/prs/`, and the report says the branches are ready locally |
