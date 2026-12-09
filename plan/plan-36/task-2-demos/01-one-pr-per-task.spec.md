# Spec: One PR per Task

1. Both `Task merge approval` modes open a Task PR after the Task's own verification passed and the PR Review said `ok`. `hands-off` then merges it with `git merge --ff-only` and pushes the Plan Branch, and GitHub shows the PR as merged.
2. The Plan Branch is pushed on creation whenever there is a remote.
3. A Task with no `ok` review never has a PR.
4. A `plan` entry and an unlabeled code entry open no PR. A fix branch of the final verification opens a fix PR first.
5. A stuck Task opens no PR, and its `## Needs human` record has `- **Picture:**`.
6. A split Task gives `<task id>a` and `<task id>b`, part `b` started from part `a`'s branch, and part `a`'s `## Not included` names part `b`. If the split would change what the user gets, the builder reports `needs-human` first.
7. `.gitattributes` gains each fold line only if it is missing, in one commit `chore(<plan id>): fold test code in PRs` on the Plan Branch, and no other line changes.
8. Without a remote, no PR is opened, and the description is saved in `plan/plan-<id>/prs/`.

| Practice run | Expected |
|---|---|
| 1 · web app, three Tasks, hands-off | three merged Task PRs, each reviewed first, test files folded |
| 2 · plan A, Task built to split | PRs `A.2a` and `A.2b` |
| 3 · Task built to be stuck | no PR, a record with a picture |
| 3 · fix to an approved Task, PR open | the fix is in that PR, review run again |
| 3 · fix to an approved Task, PR merged | a fix PR `<task id> fix(...)` |
