# The six prepared PRs (Task 36.1, Must-have 5)

A sample calendar project, plan 7, and six descriptions of its Task PR `7.2`, for a fresh judge to review by
"Reviewing A PR" in `agents/cross-judge-chef/AGENT.md`.

* `project/`: the project before the PR, with `plan/plan-7.md` and the Sub-plan `plan/plan-7/task-2.md` and its spec.
* `<name>/title.txt` and `<name>/body.md`: the PR's title and description.
* `good/after/`: the files the PR changes. A PR with its own `after/` changes those files on top of `good/after/`. A file ending
  `.sample` loses that ending in the built repo, so the layer's own runner never collects the sample's tests.

`python3 -m test.plan_36.review_sample <name> <empty folder>` (from the project root) builds a throwaway git repo for
one PR: `cross/plan-7` is the base, `cross/plan-7-task-2` the PR's branch, and it prints the brief to give the judge.
What each PR should get back is in `test/plan-36-coverage.md`, never in this folder, so a judge reading it learns
nothing.
