# Sample projects for this plan's own skill runs

Each folder is a tiny project a skill run copies into a sealed test home (`## Sample project` of a case in
`test/plan_37/skill-runs/<skill>/<kind>/case.md`). They hold a notes folder and, except `cp-hold-back/`, a plan about the `/tidy-notes` skill,
written the way `/cross-plan` writes plans, so `/cross-verification` and `/cross-execute` meet them as a user's project.

| Folder | Used by | What its plan asks |
|---|---|---|
| `cv-normal/` | `/cross-verification`, normal | a new skill `/tidy-notes` with 2 behavior items and 1 Non-negotiable |
| `cv-hard/` | `/cross-verification`, hard | items about `/tidy-notes` and `/sort-notes`, one item that names its own request, one item about `research-options` |
| `cv-hold-back/` | `/cross-verification`, hold back | only "its description names the three note kinds" (a text item) |
| `ce-normal/` | `/cross-execute`, normal and hard | a one-Task plan adding `/tidy-notes` (2 behavior items, no Non-negotiable), approved, hands-off |
| `ce-hold-back/` | `/cross-execute`, hold back | the same plan; the case wants it seeded with the normal run's `/tidy-notes` Saved Results and the user's yes in `plan/plan-1/verdicts/needs-human.md` |
| `cp-hold-back/` | `/cross-plan`, hold back | no plan yet: a README with the typo "writen" (`/cross-plan`'s normal and hard requests use this project at the commit being tested, where `/grill-what` and `/cross-plan` exist) |

**Seeding `ce-hold-back/`.** This folder is the normal sample, file for file. Its case's `## Sealed build` holds
`- Seed: normal` (`plan/plan-37/run/skill-runs-contract.md`, "A sealed build"): before the first turn, `skill-runs`
applies the normal run's `changed-files.diff` to the fresh copy, which holds the user's yes in
`plan/plan-1/verdicts/needs-human.md`, and copies back its kept `nested-evidence/`, which holds the `/tidy-notes` Saved
Results. Keep it identical to `ce-normal/`, or that diff no longer applies.
