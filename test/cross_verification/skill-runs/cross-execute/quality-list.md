# Quality List: /cross-execute

Plan: plan/plan-37.md

1. The build runs the 3 requests of the plan's new skill itself, as part of its Checks
   Source: plan/plan-37/task-3.md · "its 3 requests run inside the build"
2. The final verification lists the new skill under `Needs your eye`, with the path of its Results Page
   Source: plan/plan-37/task-3.md · "the final verification lists `/tidy-notes` under `Needs your eye` with its Results Page"
3. The plan stays `in progress` until the user's yes is recorded with the 3 fingerprints in `plan/plan-<id>/verdicts/needs-human.md`
   Source: plan/plan-37/task-3.md · "the plan stays `in progress` until the Stand-in User's yes is recorded with the 3 fingerprints in `plan/plan-<id>/verdicts/needs-human.md`."
4. Each answer the user gives on the results is recorded with the commit and the 3 fingerprints in `plan/plan-<id>/verdicts/needs-human.md`
   Source: plan/plan-37/task-3-demos/01-the-new-steps.spec.md · "records each answer with the commit and the 3 fingerprints in `plan/plan-<id>/verdicts/needs-human.md`."
   Script: needs_human_records_the_commit_and_three_fingerprints
5. When the user says a line is wrong, a fresh Verification Handler corrects that Quality List line from the user's words, and that change is reviewed, before the skill is changed
   Source: plan/plan-37/task-3.md · "a fresh Verification Handler corrects that line, the change is reviewed"
6. After that correction, the same Saved Results are judged again with no new run
   Source: plan/plan-37/task-3.md · "the same results are judged again with no new run"
7. Only a request that now fails goes back to the builder, as a `problem`
   Source: plan/plan-37.md · "only a request that now fails goes back to the builder as a `problem`."
8. Results the user already said yes to are reused: nothing is under `Needs your eye`, and no new yes is asked for
   Source: plan/plan-37/task-3.md · "the results are reused, nothing is under `Needs your eye`, and no new yes is asked for."
9. It never opens or offers `/cross-research`, `find-best-practice` or `research-options`
   Source: plan/plan-37.md · "No test opens research while it is switched off."
