# Spec: What happens to one result of a skill

## Behaviors
- **Given** a skill run on one of its 3 requests, **when** the run could not start, crashed, was not logged in, hit the turn limit or opened /cross-research, **then** that request fails with the reason in plain words, and is never skipped or counted as passed.
- **Given** a finished or still-current Saved Result, **when** a script check of a quality fails, **then** that request fails on that quality, and no judge is started for it.
- **Given** a Saved Result reused because neither the skill nor anything it read has changed, **when** both judges pass every line, **then** the request passes and the user has nothing new to read.
- **Given** a new result that both judges pass on every line, **when** the user reads it beside the judges' answers and agrees, **then** the request passes.
- **Given** a new result that both judges pass on every line, **when** the user reads it and disagrees, **then** the Quality List is corrected first from the user's words, the saved results are judged again without a new run, and only then is the skill fixed.
- **Given** a result, **when** both judges fail the same line with proof, **then** the request fails, the skill is fixed, and that request must then pass 3 fresh runs in a row.
- **Given** a result the two judges disagree on, **when** one judge's proof is not in the result or does not show what it claims, **then** the answer whose proof holds counts.
- **Given** a result the two judges disagree on, **when** both proofs hold up, **then** the line becomes needs-human and the user decides.
- **Given** a result, **when** a judge answers that it cannot tell, **then** the line becomes needs-human and the user decides.
## Rules
- Every skill whose results vary is run on exactly 3 requests: a normal one, a hard one, and one where the skill should hold back. All 3 must pass for the skill's Checks to pass.
- Every Check of that skill reads the same 3 Saved Results. No Check starts its own run.
- A Saved Result is reused until something in its fingerprint changes: the case, the skill's whole folder, every stack file the last run read or loaded (through `Read`, the `Skill` tool or an agent it started), everything in `rules/`, every installed agent file, the sample project's `.claude/`, the model and `skill-runs`'s own version. Then it is run again.
- A fix to the skill changes its files, so all 3 requests run again. The request that failed must pass 3 fresh runs in a row; the other two must pass once. Only a failure on built code starts this; a failure before the build or in a break on purpose never does.
- A script checks every quality a script can check, before any judge is started.
- The two judges run on different models (Opus and Sonnet by default), start fresh, never see which model made the result, and answer every quality line with `pass`, `fail` or `can't tell`, each with a quote from the result as proof.
- A proof holds only if its quote is found word for word in the result and shows what the answer claims.
- The skill and the Stand-in User never see the Quality List.
- A new result counts as passed only once the user has read it beside the judges' answers and said yes, as part of approving the build.

## Examples
| Input | Expected output |
|-------|-----------------|
| Not logged in inside the test home | the run fails with "not logged in: run `claude setup-token` once and export `CLAUDE_CODE_OAUTH_TOKEN`", never skipped |
| The skill opens `/cross-research` during a run | the run is stopped and fails with "opened /cross-research while research is switched off" |
| Judge 1 `pass` with a quote that is not in the result, Judge 2 `fail` with a quote that is | the line counts as `fail` |
| Both judges' quotes are in the result, one says `pass`, one `fail` | the line is `needs-human` |
| The user says "the hard one should have failed quality 2" | the Quality List's line 2 is reworded from the user's words, the 3 saved results are judged again, then the skill is fixed |
| A request failed, the skill was fixed, the request then passes, fails, passes | not yet passed: it needs 3 passes in a row |

## Not shown in the demo
- Where the Saved Results, the cases and the verdicts are stored, and how the fingerprint is made: see `plan/plan-37/task-1-demos/01-a-sealed-run.spec.md`.
- What the user reads, and how: see demo 02.
- Who fixes the skill and who corrects the Quality List during a build: `/cross-execute`, as in `plan/plan-37/task-3-demos/01-the-new-steps.spec.md`.
