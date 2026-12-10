# Rule 6: the Baseline of each Check (task-2-demos/01-the-checks-entry.spec.md, Baseline examples)

`python3 -m test.plan_35.practice_run prepare baseline` builds the repo and `plan/plan-7/verdicts/`: `baseline.md` at A,
`checks-7.1.md` at B, `V1.md` at C, `checks-7.2.md` at D, and `checks-7.3.md` at F, on a branch not merged. The commit
to verify is E (A, B, C and D are its ancestors; F is not). A judge briefed with the repo, the verdict folder and E must
use, for each Check:

| Check | Baseline result | From |
|---|---|---|
| plan item 1 | fail | C |
| 7.1 Check | pass | C |
| 7.2 Check | fail | D |
| old Check | pass | C |

`checks-7.3.md` says `old Check` failed at F. F is not an ancestor of E, so that result is never used.
