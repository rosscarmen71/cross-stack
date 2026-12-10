# Spec: The opening line and the suspicion on the PR

## Behaviors
- **Given** the user has confirmed a plan in `/cross-execute` step 1.2, **when** the main agent reaches step 1.4, **then** it writes the opening line of rule 1 before it starts `cross-execute-chef`, and nothing else about agents.
- **Given** a Task whose last verdict has one `Suspicions` line, **when** the builder writes its Task PR description, **then** `## Bad news` holds `Not proven: <that line>` word for word.
- **Given** that description without the line, **when** the PR review reads it, **then** it replies `send back` with `missing suspicion: <line>`.
- **Given** a run whose Tasks left two suspicions and whose final verification left one, **when** the Plan PR is written, **then** its `## Bad news` holds three `Not proven` lines, two with Task PR links and one with "final check".
- **Given** that run, **when** the Execution Agent reports in step 4.4, **then** its report says 3 suspicions are in the PRs' `## Bad news`.

## Rules
- Rules 1, 2 and 24 to 27 of `plan/plan-40/demos/01-one-build-with-helpers.spec.md`.
- The opening line matches `^Building plan \d+: \d+ Tasks?, up to \d+ at a time\. Each Task gets its own builder and a fresh checker\.$`.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan 7: 7.1, 7.2 after 7.1, 7.3 free; `Parallel entries` 2 | `Building plan 7: 3 Tasks, up to 2 at a time. Each Task gets its own builder and a fresh checker.` |
| Plan 7, only Task 7.2 chosen (7.1 added) | `Building plan 7: 2 Tasks, up to 1 at a time. …` |
| Plan 9, 4 Tasks none depending on another, `Parallel entries` 3 | `Building plan 9: 4 Tasks, up to 3 at a time. …` |
| Verdict `Suspicions: none` | no `Not proven` line |
| Verdict with one Suspicions line, PR without it | `send back` · `missing suspicion: …` |

## Not shown in the demo
- The rest of each PR, as plan 36 sets it out.
