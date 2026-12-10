# Sub-plan: Run a skill in a sealed test home

**plan-id:** 37  ·  **task-id:** 37.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none

## Goal
`skills/cross-verification/tools/skill-runs run` runs one skill on one request for real, in a sealed test home with a Stand-in User answering its questions, keeps what happened as a Saved Result with a fingerprint, reuses it until something it depends on changes, and fails loudly, never skipping, when a run cannot really happen.

## Why
- **Why the user wants this:** inherited from the plan: more faith in the Verification Layer, and skills judged on a reasonable outcome rather than a set answer. Plan 23 had to skip its live runs because `claude` was not logged in inside a test home folder.
- **Why this result:** every Check of a skill must read the same 3 saved results, reused until the skill or something it uses changes (ticket 43, decision record 0031). A false pass is worse than a false alarm.
- **Why this approach:** one tool does every run the same way. A copy of the stack, a new `HOME`, the command sandbox and deny rules keep runs away from the user's files; a token read from the environment is the one login that works with a new `HOME` (🟡 guess, no research).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Judging a Saved Result, deciding a line, `check`, `page` and `lint`: Task 37.2.
- Writing cases for real plans: Task 37.3.
- Testing any research skill.

## Permissions
- Live runs happen only in a test home folder and throwaway copies. The user's real `~/.claude`, this project and the other projects are never touched by them.
- The login token for live runs is read from the environment only, and is never written to a file, a log, a Saved Result or a commit.
- Old Checks that freeze text this Task changes may be changed to allow its lines. No other old Check may be loosened.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
`skill-runs run <skill folder> --kind <kind>` works as `task-1-demos/01-a-sealed-run.slides.html` and its spec show: a real run of a sample skill writes a Saved Result, a second call reuses it, a change runs it again, and every way a run can fail exits 1 with its reason.

### Final Verification
- `plan/plan-37/task-1-demos/01-a-sealed-run.slides.html` (+ `.spec.md`): what is copied where, the conversation with the Stand-in User, the Saved Result, reuse, the failures that never pass. Made with the slides playbook.
- Every Behavior, Rule and Example of `01-a-sealed-run.spec.md` holds, proven with a stub `claude` on `PATH` (`test/plan_37/stub_claude.py`) that plays back recorded stream-json and records what it was given.
- Two live smoke runs of the sample skill in `test/fixtures/plan-37/sample-project/.claude/skills/echo-back/`: the first writes a Saved Result whose `conversation.md` holds the request and the skill's reply; after one line is added to that skill in a throwaway copy, the second runs again and names the changed file. Between them, a third call says `reused`.
- **Non-negotiable 1** (plan): before and after each live smoke run, a hash of every file in `~/.claude`, this project's checkout and its sibling folders is the same; with the stub, `HOME` is the test home and no installed skill is a link into the project.
- **Non-negotiable 2** (plan): with the stub, the test home's settings hold the research deny rules; the test home holds none of the three research skills or `cross-research-chef`; played-back transcripts that open `/cross-research` through `Skill` and through `Read` each fail with "opened /cross-research while research is switched off"; a case for `find-best-practice` is refused.
- **Non-negotiable 3** (plan): with the stub, not logged in, a crash (exit 137), 25 Stand-in turns, 60 minutes (a shortened limit in the test) and a missing sandbox each exit 1 with the reason.
- **Non-negotiable 4** (plan, the Stand-in half): with the stub, no line of a sample Quality List placed next to the case appears in anything passed to the skill or the Stand-in User, nor anywhere in the test home, the stack copy or the sample project copy.
- **Non-negotiable 8** (plan): after the stub and live runs, a search for the token's value in the test homes before deletion, the Saved Results, transcripts and logs finds nothing.

## Current Delta
- Nothing runs a skill for real; `plan/plan-22/run/install_test.py` only installs from the README into a test home and lists what it got. Plan 23 skipped its live runs for lack of a login (`plan/plan-23.md` L148); plan 22's user chose to skip theirs (`plan/plan-22.md` L191).
- `skills/cross-verification/tools/` has no `skill-runs`; `skills/cross-verification/templates/` has no case or Stand-in User template.

## How 
- `skill-runs` is one executable Python 3 file using the standard library only, with `run` in this Task; 37.2 adds the rest.
- The sealed test home, doctor step, request, Stand-in User, Saved Result, fingerprint and lock exactly as the plan's How says.
- `templates/skill-case.md` is the layout of `case.md`: `Request` (word for word), `Stand-in User` (who the user is, what they answer to likely questions, "otherwise accept the recommendation"), `Sample project` (a folder in the layer's fixtures, or `this project at the commit being tested`).
- `templates/stand-in-user.md` is the Stand-in User's brief: answer as the person in the script, briefly, as they would type; never mention tests; say only `[done]` when the skill has nothing left to ask.
- The stack is the cross-skills repo that holds this `skill-runs`, copied from the working tree the Check runs in, without the verification home and `plan/`; a project's own skills come with the copy of its sample project.
- The fingerprint is the case, the skill's whole folder, every stack file the last run read or loaded (through `Read`, the `Skill` tool or an agent it started), everything in `rules/`, every installed agent file, the sample project's `.claude/`, the model and `skill-runs`'s own version, with the read and loaded files taken from the transcript and mapped back to their paths in the repo.
- `run --break <name>` (for plan 34's break on purpose) saves under `<evidence folder>/breaks/<name>/` and never touches the shared Saved Result or its history.
- Checks in `test/plan_37/test_task_1_run.py`, in the style of the existing `test/plan_<n>/` Checks, each writing Evidence.

### How out of scope
- Making runs faster, or running requests in parallel beyond what the lock allows.

## Context
- [map] Plan: Testing skills: https://github.com/rosscarmen71/cross-stack/issues/84
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [auto-yes] How do live runs get logged in inside a test home? → a token from `claude setup-token`, read from the environment only, with a doctor step that fails loudly. 🟡 guess, no research
- [auto-yes] How is a run kept away from the user's files? → a copy of the stack, a new `HOME`, a copy of the sample project, the command sandbox and deny rules; refuse to run without the sandbox. 🟡 guess, no research
- [auto-yes] Stand-in User on Sonnet, capped at 25 turns or 60 minutes. 🟡
- [auto-yes] What is in the fingerprint → the case, the skill's whole folder, every stack file the last run read or loaded (through `Read`, the `Skill` tool or an agent it started), everything in `rules/`, every installed agent file, the sample project's `.claude/`, the model and `skill-runs`'s own version; not the Claude Code version. 🟡 guess, no research
- [auto-yes] Sample skill for the smoke runs → a tiny `echo-back` skill in the fixtures' sample project, so the live runs are short and cheap.

## Other Specs
- `plan/plan-37/task-1-demos/01-a-sealed-run.spec.md`
