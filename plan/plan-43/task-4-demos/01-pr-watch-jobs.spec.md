# Spec: Watching Job PRs

What Task 43.4 adds to plan 38's `tools/pr-watch`, and where the handling is written. The behavior is `../demos/03-after-a-job-pr-opens.html` and its spec. Made with the spec playbook, because the command shows nothing but printed lines.

## Behaviors

- **Given** a project with Job PRs from branches `cross/job-…`, **when** `pr-watch check --jobs` runs, **then** it prints one line per event not yet listed in `<git common dir>/cross/job-pr-events.md` and exits 1, or prints nothing and exits 0.
- **Given** the same, **when** `pr-watch wait --jobs` runs, **then** it repeats the check every 60 seconds and ends on the first check that finds an event, printing it and exiting 0.
- **Given** every Job PR is merged or closed and every event is handled, **when** `pr-watch wait --jobs` runs, **then** it prints `nothing left to watch` and exits 3.
- **Given** a project with plan runs and Job PRs, **when** `pr-watch check --all` runs, **then** it prints the events of both.
- **Given** any project, **when** any of these runs, **then** no file and no git ref changes.
- **Given** the chat handled an event, **when** it is done, **then** one line `- <event id> · <date> · <what was done>` is added to the log, and the event is not printed again.

## Rules

1. **Which PRs.** Every PR, open, merged or closed, whose head branch matches `^cross/job-`, read with the same `gh pr list` call as plan 38's spec. A Job PR's base is the default branch, or the Job Branch below it.
2. **Events and ids** are plan 38's table, with one difference: `main moved` (`main:<pr>:<sha>`) is reported for every open Job PR whose base on GitHub has a commit that is not a `base:<pr>:<sha>` line in the log.
3. **The log** is `<git common dir>/cross/job-pr-events.md`, made by the chat the first time it handles an event. Its lines follow plan 38's log format, with `pushed:<pr>:<sha>` and `base:<pr>:<sha>`.
4. **Output and exit codes** are plan 38's. `--jobs` and a plan id cannot be given together; `--all` includes both.
5. **Handling** is written once, in `skills/job-pr/SKILL.md` "After It Opens", as the ten rules of `../demos/03-after-a-job-pr-opens.spec.md` with one subsection per path group of the tree: Merged, Closed Without Merging, A Change Is Asked For, Main Moves, Someone Else Pushes, The PR Below Is Merged.
6. **Who reads it.** `/cross-verification`'s Input section gains one line: "First, run `tools/pr-watch check --jobs` and handle what it prints, as `job-pr` "After It Opens" says." `skills/cross-execute/playbooks/pr-events.md` "Noticing" (plan 38) gains one line: events of `cross/job-` PRs are handled by `skills/job-pr/SKILL.md` "After It Opens".
7. **`docs/branches.md`** gains a short part on Job Branches: their name, that they start from main on GitHub, and that they are deleted once merged.

## Examples

| Situation | `pr-watch check --jobs` prints | Exit |
|---|---|---|
| Nothing happened | nothing | 0 |
| #12 merged by the user with "Squash and merge" | `merged:12 · #12 cross/job-verification-2026-12-09-first-tests → main · merged · you · <url>` | 1 |
| A comment "also test the empty list" on #31 | `comment:<id> · #31 cross/job-verification-2026-12-09-better-tests → main · comment · you · <url>`, then the text | 1 |
| The build's reply below it | nothing (it carries the marker) | 0 |
| Main moved while #31 is open | `main:31:<sha> · #31 … → main · main moved · · <url>` | 1 |
| #30 merged while #31 is based on it | `merged:30 · …`; after the chat moves #31 onto main, nothing more for it | 1 |
| `gh` logged out | `cannot check GitHub: gh is not logged in` | 2 |
| `pr-watch wait --jobs`, everything merged and handled | `nothing left to watch` | 3 |

## Not shown in the demo

n/a
