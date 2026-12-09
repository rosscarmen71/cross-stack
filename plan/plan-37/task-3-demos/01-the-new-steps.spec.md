# Spec: /cross-verification tests skills, and you read the results

## Behaviors
- **Given** a plan with Final Verification items that can only be checked by running a skill or agent, **when** `/cross-verification` runs, **then** it follows `playbooks/skill-runs.md` for them: one `skill-runs/<skill>/` folder per skill, wherever plans 32 and 33 put that item's Checks.
- **Given** those items, **when** the playbook writes `quality-list.md`, **then** every line comes from the plan, its Sub-plans or their demos and specs, names that source, and may be reworded but adds no wish of its own; `skill-runs lint` passes.
- **Given** a skill, **when** the playbook writes its cases, **then** there are exactly three, `normal/`, `hard/` and `hold-back/`, each with a request typed as the user would, a Stand-in User script and a sample project, and the hold-back request is one where the plan says the skill should do less (confirm, decline, or stop early).
- **Given** a plan that names its own requests, **when** the cases are written, **then** those requests are used word for word.
- **Given** an item about a skill, **when** its Check is written, **then** it calls `skill-runs check <skill folder> --lines <the lines from that item>`, and every Check of that skill reads the same 3 Saved Results.
- **Given** a skill that does not exist yet, **when** the red-first run reaches its Checks, **then** they are red for the right reason with no run.
- **Given** a skill that exists today, **when** the red-first run reaches its Checks, **then** its 3 requests are run and judged, and each line that already passes is reported as already true.
- **Given** an item about `/cross-research`, `find-best-practice` or `research-options` while research is off, **when** `/cross-verification` meets it, **then** it is reported `uncovered: waits until research is ready`, and no case is written.
- **Given** a Task's or the final verification, **when** a skill has new Saved Results since the user's last yes, **then** the judge's verdict lists it under `Needs your eye` with the counts and the Results Page path, and a Task whose only open lines are these still passes.
- **Given** the final verification lists skills under `Needs your eye`, **when** the Execution Agent reaches step 4, **then** it runs `skill-runs page` for each, shows the user every path, and records each answer with the commit and the 3 fingerprints in `plan/plan-<id>/verdicts/needs-human.md`.
- **Given** the user disagrees with a line, **when** the Execution Agent acts on it, **then** a fresh Verification Handler corrects that Quality List line from the user's words, the change is reviewed as plan 34 says, the same Saved Results are judged again with no new run, and only a request that now fails goes back to the builder as a `problem`.
- **Given** a Non-negotiable checked by a skill run, **when** the judge breaks it on purpose (plan 34), **then** it changes the skill's text in the throwaway copy and reruns only the one request it names as showing it best.
- **Given** the README's Install, **when** a user reads it, **then** three lines say that testing skills needs `claude setup-token` once and `CLAUDE_CODE_OAUTH_TOKEN` exported in the shell that starts a build.

## Rules
- The playbook adds no new kind of Check status: a skill Check passes, fails, or is `needs-human` as plan 34 defines.
- Cases and the Quality List are part of the Verification Layer: the builder never sees them.
- Only the lines named in the plan's Current Delta change; every other line stays word for word.

## Examples
| Input | Expected output |
|-------|-----------------|
| sample plan: new skill `/tidy-notes`, 2 items about its behavior, 1 Non-negotiable | `skill-runs/tidy-notes/` with a 3-line Quality List, 3 cases, 3 Checks, red for the right reason with 0 runs |
| sample plan: only "its description names the three note kinds" | 1 ordinary text Check, no `skill-runs/` folder |
| final verdict with `/tidy-notes` new | `Needs your eye: /tidy-notes · 3 new · 2 pass · 1 needs your eye · <evidence>/skill-runs/tidy-notes/results.html` |
| user: "the hard one should fail line 2" | Quality List line 2 corrected, re-judged, `hard` fails, builder gets a `problem` |

## Not shown in the demo
- The practice runs use a Stand-in User for the person running `/cross-verification` and `/cross-execute`.
- The exact wording of the new lines is left to the build, inside the rules above.
