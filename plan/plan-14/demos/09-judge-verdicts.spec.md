# Spec: The Judge's verdict names which kind of red each failure is

## Behaviors
- **Given** an older Check the running plan listed as changed and edited in place, **when** it is red because its work is not finished, **then** the failure says `listed change`, gives the requirement before and after, and judges only the updated one: red means not met yet, green means met.
- **Given** a red Check the running plan did not list but its demos intend, **when** the Judge writes the verdict, **then** the failure says `missed impact`, quotes what in the plan's demos intends it, states that the Check must be updated and approved before done, and adds 1 to the run report's missed impacts.
- **Given** a red Check nothing in the plan intends, **when** the Judge writes the verdict, **then** the failure says `regression` with the cause at file and line, and the result is `problem`.
- **Given** a red Check whose intent the plan's demos and specs do not settle, **when** the Judge writes the verdict, **then** the failure says `unclear: ask the user`, with one question you can answer without reading the code.
- **Given** a red Check whose behavior is unchanged but which broke because a file or wording moved, **when** the Judge writes the verdict, **then** the failure says `brittle Check` (which replaces `moved code`), and the next step is to make the Check test the behavior, recorded with no approval.
- **Given** a Check that fails then passes on a rerun because it is unreliable, **when** the Judge writes the verdict, **then** the failure says `flaky Check` with what makes it unreliable, and the next step is one try at making it reliable. **When** it is still flaky after that try, **then** the verdict says what was tried, it is quarantined with a reason and a deadline, you are told, and it never counts as a pass.
- **Given** Checks that could not run because the environment is broken, **when** the Judge writes the verdict, **then** the failure says `could not run: environment` and what is broken, has no owning Task, quarantines nothing, never counts as a pass, and says they run again once it is fixed.
- **Given** a red Check the running plan did not cause, **when** the Judge writes the verdict, **then** the failure says `red on main: not caused by this plan`, names the cause, has no owning Task, says you are told now, does not block the running plan, and gives your three choices with the recommended one first: fix it first, the Check is outdated, or start anyway for one run.

## Rules
- The Judge never changes a Check (unchanged from today).
- Every failure is exactly one of: `expected: unfinished work`, `listed change`, `missed impact`, `regression`, `unclear: ask the user`, `brittle Check`, `flaky Check`, `could not run: environment`, `red on main: not caused by this plan`.
- Today's `problem` splits into `regression`, `missed impact` and `unclear`; `moved code` becomes part of `brittle Check`.

## Examples
See the eight tabs of `09-judge-verdicts.html`: tree 02's outcomes that leave a failure, plus tree 01's brittle Check.

## Not shown in the demo
- Plan A and its file lines are made up.
- The verdict keeps today's layout. The highlighted parts are what is new.
