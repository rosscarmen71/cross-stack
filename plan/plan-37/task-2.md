# Sub-plan: Two judges, and the Results Page

**plan-id:** 37  ·  **task-id:** 37.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 37.1

## Goal
`skill-runs` judges a Saved Result on its Quality List (a script first, then two fresh judges on Opus and Sonnet, line by line with proof), decides every line by a fixed rule, runs a fixed skill's failed request 3 times in a row, answers a Check with `check`, catches a badly sourced Quality List with `lint`, and makes the Results Page with `page`.

## Why
- **Why the user wants this:** inherited from the plan.
- **Why this result:** ticket 43: a script checks what it can; for judgment calls, two fresh judges on different models go line by line with proof; if they disagree, the proof decides; if it can't, or a judge can't tell, it is `needs-human`. The judges don't know which model made what. The user reads all 3 results beside the judges' answers.
- **Why this approach:** the decision rule is code, so it is the same every time and needs no third agent; a quote that is not in the result is the plainest proof that fails to hold up (🟡).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Running a skill: Task 37.1 (used here as it is).
- Where cases come from, and how a build shows the page to the user: Task 37.3.

## Permissions
- As the plan. Live judge calls run in an empty temporary folder and read only what they are given.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
`skill-runs judge`, `check`, `page` and `lint` work as `task-2-demos/01-judging.spec.md` says, the Results Page looks and behaves like the plan's demo 02, and both live judges have judged 4 hand-made Saved Results as expected.

### Final Verification
- `plan/plan-37/task-2-demos/01-judging.spec.md`: script checks first, the two judges, dropped quotes, deciding a line, reuse of verdicts, 3 in a row, `check`'s exit codes, `page` and `lint`. Made with the spec playbook.
- `plan/plan-37/demos/02-reading-the-results.html` (+ `.spec.md`): `skill-runs page` on the 4 hand-made results makes a page that a headless browser shows with the same parts as the demo: tabs with dots, the whole conversation, every line with Judge 1, Judge 2 and what it counts as, clicking a line shows both proofs with the quotes highlighted, and the footer.
- Every Behavior, Rule and Example of `01-judging.spec.md` holds with a stub `claude` that returns recorded judge answers.
- The two live judges, on the 4 hand-made Saved Results in `test/fixtures/plan-37/judging/` (A a clear pass, B a clear fail, C a near-miss, D a real borderline case), give: A passes; B fails on the expected line; on C and D every quote they give is found in the result, and D is either `needs-human` or an agreement with quotes found (8 judge answers). The dropped-quote and disagreement paths are proven with the stub and hand-made verdicts only, because live judges are not certain to misquote or disagree.
- **Non-negotiable 4** (plan, the judge half): with the stub, no model name or id from `run.json` appears in anything passed to a judge.
- **Non-negotiable 3** (plan, the judge half): a judge call that crashes, times out or returns text that is not the expected answer form makes `check` exit 1 with the reason, never 0.

## Current Delta
- `GLOSSARY.md` L68 defines the Quality List and decision record 0031 says how judging works, but nothing does it. `skills/cross-verification/templates/` has no judge brief.

## How 
- The two judges, deciding a line, 3 in a row, `check`, `page` and `lint` exactly as the plan's How says.
- `templates/quality-judge.md` is the judges' brief: read the request and the result, answer every line `pass`, `fail`, `can't tell` or `n/a` with a quote copied word for word from the result and one sentence on why, as JSON in a fixed form; strict when in doubt; never guess at the model or the plan.
- Model names are removed from the Saved Result by replacing every model id and the words Opus, Sonnet, Haiku and Claude's model names that appear in `run.json` or the transcript's init line with `the assistant`.
- The Results Page is made by `skill-runs page` from the verdicts and Saved Results alone, with the layout of demo 02, and saved as `<evidence folder>/skill-runs/<skill>/results.html`.
- Checks in `test/plan_37/test_task_2_judge.py`; the page is checked in a headless browser with the project's verify skill and its screenshots kept as Evidence.

### How out of scope
- Any change to how a line is decided beyond the plan's rule.

## Context
- [map] Plan: Testing skills: https://github.com/rosscarmen71/cross-stack/issues/84
- [map] How does /cross-verification decide on its Checks?: https://github.com/rosscarmen71/cross-stack/issues/43
- [map] Which pstack skills come in?: https://github.com/rosscarmen71/cross-stack/issues/37
- [auto-yes] Which two judge models? → Opus and Sonnet. 🟡
- [auto-yes] What does "the proof decides" mean? → a quote not found word for word is dropped; two valid answers that still disagree are `needs-human`; no third judge. 🟡
- [auto-yes] How are judges proven without many live runs? → 4 hand-made Saved Results judged live once (8 judge answers), held only to what is certain, plus stub Checks and hand-made verdicts for every decision path.

## Other Specs
- `plan/plan-37/task-2-demos/01-judging.spec.md`
- `plan/plan-37/demos/01-what-happens-to-a-result.spec.md`
- `plan/plan-37/demos/02-reading-the-results.spec.md`
