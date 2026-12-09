# Spec: tools/pr-watch

What `tools/pr-watch` reports, for Task 38.2. It is the one place that works out what happened to a run's PRs on GitHub, so the chat, the catch-up and the Execution Agent always see the same events. The rules it serves are rules 8 to 10 of `../demos/01-a-run-with-merges.spec.md`. Made with the spec playbook, because the command shows nothing but printed lines.

## Behaviors
- **Given** plan 7 has PRs from branches `cross/plan-7…`, **when** `pr-watch check 7` runs, **then** it prints one line for each event not yet listed in `plan/plan-7/pr-events.md`, and exits 1, or prints nothing and exits 0 when there is none.
- **Given** the same, **when** `pr-watch wait 7` runs, **then** it repeats the check every 60 seconds and ends on the first check that finds an event, printing the events and exiting 0.
- **Given** every PR of plan 7 is merged or closed and every event is handled, **when** `pr-watch wait 7` runs, **then** it prints `nothing left to watch` and exits 3, and the chat does not start it again.
- **Given** `gh` is missing, not logged in, or the project has no GitHub remote, **when** either command runs, **then** it prints one line `cannot check GitHub: <reason>` and exits 2.
- **Given** any project, **when** either command runs, **then** no file and no git ref changes: it only reads through `gh` and `git ls-remote`.
- **Given** a project with several plans, **when** `pr-watch check --all` runs, **then** it checks every plan that has a branch `cross/plan-<id>` on `origin` or a `plan/plan-<id>/pr-events.md`, and prints their events together.

## Rules
- **Python 3 standard library only**, like `tools/show-plan` and plan 31's `tools/plan-waits`, run from anywhere inside the project.
- **Which PRs.** Every PR, open, merged or closed, whose head branch matches `^cross/plan-<id>(-.+)?$` and is not `cross/plan-<id>-pictures`, read with `gh pr list --state all --limit 500 --json number,title,url,headRefName,baseRefName,state,isDraft,headRefOid,mergedAt,mergedBy,closedAt`.
- **The events, and their ids:**

  | Event | Id | When |
  |---|---|---|
  | merged | `merged:<pr>` | `state` is `MERGED` |
  | closed without merging | `closed:<pr>` | `state` is `CLOSED` |
  | reopened | `reopened:<pr>:<n>` | `state` is `OPEN` and `closed:<pr>` is in the log; `<n>` counts reopenings |
  | review submitted | `review:<id>` | a review in `gh pr view <pr> --json reviews`, whatever its state |
  | single comment | `comment:<id>` | a PR comment, from `gh pr view <pr> --json comments` |
  | line comment | `line:<id>` | a comment on a line, from `gh api repos/<owner>/<repo>/pulls/<pr>/comments`, that belongs to no review already reported |
  | someone else's commits | `push:<pr>:<sha>` | the PR's `headRefOid` is not a `pushed:<sha>` line in the log |
  | main moved | `main:<sha>` | the Plan PR is open and `git ls-remote origin <its base>` gives a commit that is not a `base:<sha>` line in the log |

- **Ignored:** any comment, line comment or review whose text contains `<!-- cross-execute -->`, and pending reviews, which GitHub does not show.
- **The log** `plan/plan-<id>/pr-events.md` is written only by the Execution Agent (rule 10). One line per handled event id, `- <event id> · <date> · <what was done>`, plus `- pushed:<sha>` for every commit the run pushed to a PR and `- base:<sha>` for the main commit the Plan Branch last took in. `pr-watch` only reads it.
- **Output.** One line per event: `<event id> · #<pr> <head> → <base> · <kind> · <who> · <url>`, and, for a comment or review, its text on the next lines, indented. `--json` prints a list of objects with the keys `id`, `kind`, `pr`, `head`, `base`, `by`, `at`, `url` and `body`.
- **Exit codes.** `check`: 0 nothing new, 1 events printed, 2 cannot read. `wait`: 0 events printed, 2 cannot read, 3 nothing left to watch. `--every <seconds>` changes the wait between checks, at least 15.
- **Cost.** One `gh pr list` per check, plus one `gh pr view` and one `gh api` call for each PR that is open or changed since the last check: about 600 calls an hour with ten open PRs, under GitHub's 5,000.

## Examples
| Situation | `pr-watch check 7` prints | Exit |
|-----------|---------------------------|------|
| Nothing happened | nothing | 0 |
| The user merged #41 with "Rebase and merge" | `merged:41 · #41 cross/plan-7-task-1 → cross/plan-7 · merged · rosscarmen71 · <url>` | 1 |
| The user left a single comment "make the color darker" on #42 | `comment:<id> · #42 cross/plan-7-task-2 → cross/plan-7 · comment · rosscarmen71 · <url>` then the text | 1 |
| The build replied below that comment | nothing (the reply carries the marker) | 0 |
| The user is writing a review but has not submitted it | nothing | 0 |
| The user submitted that review, with two line comments | `review:<id>` and its text, then each `line:<id>` of it is not repeated | 1 |
| Main moved while the Plan PR #44 is open | `main:<sha> · #44 cross/plan-7 → main · main moved · · <url>` | 1 |
| The user pushed a commit to #42 from GitHub's editor | `push:42:<sha> · … · someone else's commits · rosscarmen71 · <url>` | 1 |
| The user closed #42, then reopened it | `closed:42`, and after it is handled, `reopened:42:1` | 1 |
| `gh auth status` fails | `cannot check GitHub: gh is not logged in` | 2 |
| `pr-watch wait 7`, every PR merged and handled | `nothing left to watch` | 3 |

## Not shown in the demo
n/a
