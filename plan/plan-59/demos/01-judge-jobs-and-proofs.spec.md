# Spec: Judge Jobs and their Catch Proofs

## Behaviors
- **Given** a `/cross-execute` or `/cross-verification` run, **when** it starts a judge for one of the six Judge Jobs (check-in, old problems, changed-Check review, coverage, Task verification, final verification), **then** the judge runs on the model `tools/judge-model <job>` prints: `sonnet high` when that job's Catch Proof in `plan/plan-59/catch-proof.md` (or a later proof file it points to) passes and is current, and otherwise `opus medium` with one line saying why.
- **Given** a Judge Job other than check-in, **when** its Catch Proof runs, **then** every Caught Break of that job in the judges' Break Collection is judged 3 times by an Opus judge and 3 times by a Sonnet judge, and 5 times each when the two disagree. Each break is put back alone into a throwaway copy of its project.
- **Given** the check-in job, **when** it is proven, **then** the proof shows that every check-in is followed by the Task's own verification on that job's model, with nothing excused. It also measures the cost per answer on 3 Opus and 3 Sonnet check-ins of the same state. No Caught Breaks are replayed.
- **Given** a finished proof, **when** Sonnet caught every Caught Break at least as often as Opus **and** its average cost per answer was at least 25% below Opus's, **then** the job's result is `sonnet high`. Otherwise it is `opus medium`, with the reason: the break missed and the counts, or the percentage saved.
- **Given** a break that Opus catches 0 times in its runs, **then** it is not a Caught Break: the table lists it as "not counted" with the reason, and it decides nothing.
- **Given** the proofs are running, **when** the next judge run would bring their total cost past $400, **then** they stop before that run and ask the user: go on with the jobs left (with an estimate), or keep those jobs on Opus. Jobs run cheapest first.

## Rules
- PR Review is proven in plan 58, not here. Checking a /cross-mode job and test-team runs keep their model.
- The judges' Break Collection holds Evonics_Gym's 6 replayable past catches as Caught Breaks: docs-count conflict, board-step bug, fooled boards Check, weak cell-(0,0) Check, skip-fooled guard (planted, because it was never committed) and file-mode guard hole. It also holds one planted break for each rule of a job that no past catch reaches.
- The plan is done when every job has a table and `judge-model` prints what the table says, even if every job stays on Opus.
- Each table records the sha256 of `agents/cross-judge-chef/AGENT.md` and of the playbook text that briefs that job.

## Examples
| Input | Expected output |
|-------|-----------------|
| Task verification: all breaks Sonnet ≥ Opus, cost 44% less | `sonnet high` |
| Coverage: all breaks Sonnet ≥ Opus, cost 15% less | `opus medium` · "not 25% cheaper (15%)" |
| Final verification: fooled boards Check Opus 3/5, Sonnet 2/5 | `opus medium` · "missed fooled boards Check 2/5 vs 3/5" |
| Proofs total $343, next run about $45 | stop and ask before it |
| No proof file for old problems | `opus medium` · "no Catch Proof" |

## Not shown in the demo
- All numbers and hashes are made up.
- How a break is put back (revert of a fix commit or a planted patch) and how a catch is scored are in the plan's `how`.
