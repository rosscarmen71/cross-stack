
### Branches

![The Plan Branch, two Task Branches and how they merge](images/branches.svg)

The real names are `cross/plan-7` for the Plan Branch and `cross/plan-7-task-1` for a Task Branch. The Plan Branch is created first and the Checks are committed on it, so every Task Branch starts with them. A Task Branch always takes in the Plan Branch and is verified again before it merges, and it merges by fast-forward, so the Plan Branch only ever holds commits a Judge has passed. Git rules are in [`new-branch.md`](../skills/cross-execute/playbooks/new-branch.md), [`merge.md`](../skills/cross-execute/playbooks/merge.md), [`opening-a-pr.md`](../skills/cross-execute/playbooks/opening-a-pr.md) and [`shipping.md`](../skills/cross-execute/playbooks/shipping.md).