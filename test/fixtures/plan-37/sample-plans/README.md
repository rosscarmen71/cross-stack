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

**Open point, `ce-hold-back/`.** The plan wants the hold-back sample seeded with the `/tidy-notes` Saved Results and the
yes of `/cross-execute`'s normal run. Those exist only after that run, and inside its sealed test home, which is deleted
when the run ends; `plan/plan-37/run/skill-runs-contract.md` has no step that keeps them or seeds a sample project with
them. Until it does, this folder is the normal sample unseeded, and the hold-back Check fails on the line that needs the
seed.
