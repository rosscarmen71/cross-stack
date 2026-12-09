# Spec: What happens before a Check is trusted

## Behaviors
- **Given** an approved item with one clear way to test it, **when** its Checks are written, **then** one Check uses the real app or skill as a person would, the detailed cases go through the outside of a piece the plan names (or the whole thing, if it names none), no Check tests the inside of a piece unless the request is about that file, and each new Check fails now for the right reason.
- **Given** a project's first Checks, an item the rule gives no clear way to test, or a Check that was fooled or rejected, **when** its Checks are written, **then** at least 3 ways are compared, the one most likely to catch a real break wins and then the simplest, nobody is asked, and one line says "chose X over Y and Z because …".
- **Given** a Check that proves a Non-negotiable, **when** the Non-negotiable is broken on purpose in a throwaway copy and the Check fails, **then** the Check is trusted, and the break tried and the failure seen are recorded.
- **Given** a Check that proves a Non-negotiable, **when** the Non-negotiable is broken on purpose in a throwaway copy and the Check still passes, **then** it is a `fooled Check`: a fresh Verification Handler makes it stricter after comparing 3 ways, a second fresh agent reviews the change, and the next verification tries the break again. Each redo uses one fix attempt.
- **Given** an existing Check, **when** the change touches only wording, such as a typo in a comment or a failure message, and nothing it asserts or how it runs, **then** nobody reviews the change.
- **Given** an existing Check that changed in any other way, during a plan's verification or in the middle of a Task, **when** a second fresh agent finds that the plan asked for it or it is a repair that still demands the same thing, that it checks no less, and that it still fails when the code is broken on purpose, **then** the change is kept, and a builder who asked for it hears only "approved".
- **Given** an existing Check that changed in any other way, **when** the second fresh agent says no to any of the three questions, **then** the change is undone, a fresh Verification Handler redoes it after comparing 3 ways, the redo is reviewed again, and a builder who asked for it hears only "rejected".
- **Given** a Check, **when** it runs and passes, **then** it counts as passed.
- **Given** a Check, **when** it runs and fails, **then** its message says in plain words what was expected and what was found.
- **Given** a Check, **when** it crashes, is skipped, or cannot run, such as when a tool it needs is missing, **then** it counts as failed, never as passed.
- **Given** a Check, **when** it fails one time and passes the other because the Check itself is unreliable, **then** it is a flaky Check and is repaired, and it is never re-run until it happens to pass.
- **Given** a Check for an item marked 🟡, which only the user can judge, **when** it runs, **then** it captures a picture beside the item's demo and reports `needs-human`, it does not count as passed until the user says so, and everything that does not depend on it carries on.

## Rules
- A false pass is worse than a false alarm. When it is unclear whether a Check passed, it did not.
- Every Check runs on its own and in any order, and gives the same result.
- A Check reaches the code only through a piece the plan names, or through the whole app or skill. It reads no file inside a piece unless the request is about that exact file.
- The comparison of 3 ways happens only in the three tricky cases: a project's first Checks, an item the rule gives no clear way to test, and a Check that was fooled or rejected. Its line goes in the Why column of the Check's history row in a one-set project, and in a comment at the top of the Check otherwise (a project filed by plan, whose Coverage Map has no place for it).
- Breaking a Non-negotiable on purpose happens only in a throwaway copy of the project, never in the project or the Task's worktree.
- The second fresh agent that reviews a changed Check is never the agent that made the change. It is a `cross-judge-chef`, started by whoever started the maker.
- A builder never sees a Check, a Check's diff or the reviewer's reasons. It hears only `approved` or `rejected`.
- A `needs-human` Check has no new tag: the item is the one already marked 🟡 in the plan, and `needs-human` is the word builds already use.
- The user's yes to a `needs-human` Check holds for the commit they looked at. A later verification asks again only if a file in that item's Task changed since.

## Examples
| Input | Expected output |
|-------|-----------------|
| Item "the Save button stores the note", plan names the `notes` module | One Check clicks Save in the real app. Empty, very long and duplicate notes are tested through `notes`' public entry. No Check imports `notes/storage_internal.py`. |
| First Checks of a brand-new project | 3 ways compared, one line: "chose driving the CLI over importing `app.main` and over a snapshot test because only it catches a broken argument parser" |
| Non-negotiable "no file outside `docs/` changes"; the throwaway copy also edits `src/a.py` | Its guard Check fails. Recorded: the break tried, the copy's path, and the failure message seen. |
| The same Non-negotiable; the guard only looks at `src/` | It is fooled by a change to `scripts/b.sh`. It is made stricter to cover every path outside `docs/`, and the break is tried again. |
| A Verification Handler, mid-Task, widens a timeout from 2 s to 10 s with no plan line asking for it | The reviewer answers "checks less", the change is reverted, a fresh handler redoes the item, and the builder hears only "rejected". |
| A Verification Handler fixes a typo in a Check's comment | No reviewer is started. |
| A Check's test is marked `skip` because a browser is missing | It counts as failed, with "could not run: no browser found". |
| Item 🟡 "the page feels calm" | A Check saves a screenshot beside `demos/02-page.html`, the result is `needs-human`, and the Tasks that do not depend on it go on. |

## Not shown in the demo
- Where the Checks live and how they are labelled: that is [Plan: One set of tests](https://github.com/rosscarmen71/cross-stack/issues/81) (plan 32).
- Who starts the reviewer: the Execution Sub-agent inside a Task, the Execution Agent for a change it asked for, and `/cross-verification`'s own judge for a whole run.
- When a Non-negotiable is broken: once the code is built, by the judge, at each Task's own verification and at the final verification, in a throwaway copy. Before the build a new Non-negotiable's Check fails anyway, so a break then would prove nothing. Guard Checks are also broken once when they are written.
- Where the reviewer's reasons go: `<evidence folder>/check-reviews/<commit>.md`, never committed, and hidden from builders by the hook that already hides the Evidence.
- Skills, whose results vary, are judged as [Plan: Testing skills](https://github.com/rosscarmen71/cross-stack/issues/84) says. This plan's rules still apply to their Checks.
