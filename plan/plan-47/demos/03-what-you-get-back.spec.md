# Spec: What you get back from each long job

What `03-what-you-get-back.html` shows: the user's request and the last message `/cross-mode` sends, for each of the twelve long jobs plus "stop for now". Every behavior, rule and example is a requirement. The projects, PR numbers, times and numbers in the demo are made up.

## Behaviors

- **Given** a long job ends, **when** `/cross-mode` writes its last message, **then** the first sentence says, in the user's words, what they wanted and why, as plan 46's `## Start` rule says.
- **Given** a long job that changes the project ends, **when** it writes its last message, **then** the message lists every Job PR it opened, as `https://github.com/<owner>/<repo>/pull/<number>`, says each waits for the user to merge, and says that it merged nothing.
- **Given** a long job that only looks (finding a cause, testing a skill) ends, **when** it writes its last message, **then** it says it changed nothing and ends with one line offering the next job, which starts only on a yes.
- **Given** any last message, **when** it states a number, a cause or a result, **then** the same sentence says whether it was measured, worked out or guessed.
- **Given** any last message, **when** it explains a result, **then** it has a picture: a table, a bar chart in text, a call tree or a screenshot.

## Rules

1. **Each job's last message holds what its pstack playbook's "Reply" line names**, in plan 46's `## Writing the reply` style, with these additions:
   - Working alone: the Exit Condition, whether it was met and how it was checked, a table of tries (change, effect, kept or thrown away), the Job PRs (side fixes named as such), and choices made for the user.
   - Stopping for now: where it is in the playbook, what is on disk (the `wip:` commit and its branch, whether its tests pass), that nothing was pushed and no PR opened, the Resume Note's path, and the first action on resume.
   - Picking up: where the earlier job stopped, what it redid (ideally nothing), what it re-checked on the real thing, and the outcome.
   - Looking after a PR: the mode, a table of each comment, bot comment and check with what was done, and the watcher's verdict. When ready: "It is yours to merge. I did not merge it."
   - Improving one number: the number before and after as a text bar chart with the percent change, the target and whether it was met, tries kept and thrown away, each kept change on one line, the `decision.tsv` path, and the next idea with a guess.
   - Finding a cause live: a call tree or flame-chart picture, the cause with file and line, how the mechanism was proven, the capture's path, and "Want me to fix it?".
   - Reading a recording: a table of the heaviest functions with time and source, the cause, whether a second recording confirmed it, and "Want me to fix it?".
   - Matching a picture: a table of each state with its pixel difference, where the baseline is and that it was never edited.
   - Testing a skill: a table of the rubric for each version, how it was run and judged blind, whether the chat agrees with the judge, and a recommendation with "Say 'keep it' and I'll make it a PR."
   - Writing a skill: what the skill does, its path and length, the real runs and their result, and the Job PR.
   - Running a big project and working through a list: a table of each piece with its PR, its checker's verdict and the commit it covers, its state, and any "merge #n first"; how many helpers ran and why; what was dropped; what waits on the user.
   - Cleaning up: free space before and after, how many were removed, and a table of each one kept with its reason.
2. **No made-up links.** Every link is to something the job made or read.
3. **No long dash, and no colon joining two sentences,** as poteto-mode's reply rules say.

## Examples

| Input | Expected output |
|---|---|
| a Hillclimb that met "at least 50% faster" | `before ██████ 820 ms` / `after ██ 260 ms (-68%)` and "Measured with the frozen harness" |
| a list where item 3 builds on item 2 | the table row for item 3 says "builds on #31, merge it first" |
| a forensics run with one recording | "This is the strongest guess the recording supports. I had no second recording to confirm it." |

## Not shown in the demo

- The messages before the last one (the start, progress lines, questions).
- Real data: every project, number and PR in the demo is made up.
- A job that stopped at a dead end: its last message says what is wrong, what was tried and why it is stuck, as ticket 49 says, in place of the PR list.
