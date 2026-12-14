# Spec: Misses, stale proofs and the cost summary

## Behaviors
- **Given** a job on Sonnet whose proof recorded a sha256 for `agents/cross-judge-chef/AGENT.md` or its briefing playbook, **when** either file changes, **then** `judge-model <job>` prints `opus medium` · "proof stale: judge instructions changed" until a new proof passes.
- **Given** a Task whose own verification ran on Sonnet and said pass at commit X, **when** a later verification in the same plan finds a Check failing in that Task's part of the layer, and the Execution Agent re-runs that Check at X and it fails there too, **then** it is a Judge Miss: `judge-model miss task --check <id> --at X` is recorded, the job prints `opus medium` · "missed <Check> at <commit>" from then on for every run on this computer, and the missed state is added to the judges' Break Collection in the plan's PR.
- **Given** the same situation for any other Sonnet job (a coverage judge that called a weak Check covered, later shown by a saved Fooling Trick; a changed-Check review that approved a weaker Check), **then** the same happens for that job.
- **Given** the user says a Sonnet judge missed a bug, **then** the same `miss` is recorded on their word.
- **Given** a job with a miss record, **when** a new Catch Proof that includes the missed break passes, **then** the record is closed and the job goes back to `sonnet high`.
- **Given** any `/cross-execute` run, **when** it ends with its cost (plan 54), **then** every judge row is named `judge · <job>`, shows its model, and a job on Opus because of its proof shows one `stayed:` line with the reason.

## Rules
- No job ever runs on Sonnet without a current, passing proof and no open miss: the tool fails closed to `opus medium`.
- A user's change to the `Model: judges` Run Setting for a run still wins over `judge-model` for that run.
- One "after" replay of Evonics_Gym plan 6 at plan 59's Plan Branch tip: "failures not found" = 0 decides. Money and minutes are shown next to plan 54's 3 "before" replays and decide nothing, and the map's "verification cost per plan halved" target is read there.

## Examples
| Input | Expected output |
|-------|-----------------|
| One byte added to `agents/cross-judge-chef/AGENT.md` | all six jobs print `opus medium` · "proof stale" |
| Planted: Sonnet Task verification passes a broken board step, final verification catches it | job `task` → `opus medium` in the same run; a miss record and a new Caught Break |
| Final verification finds a failure that also fails at X, but the Check was added after X | not a miss |
| A run where every job is proven | cost summary shows six `judge · <job>` rows with their models |

## Not shown in the demo
- All numbers are made up.
- The miss record lives on this computer (in the shared git dir), like plan 58's Claims, so every run here sees it at once.
