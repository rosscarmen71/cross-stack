
### The life of one Task

![The life of one Task, from reading its Sub-plan to merging](images/task-life-cycle.svg)

An **Actionable Item** is one small outcome inside a Task, usually one commit. The steps are in [`handle-task.md`](../skills/cross-execute/playbooks/handle-task.md) and [`task-decompose.md`](../skills/cross-execute/playbooks/task-decompose.md). How an item is built depends on its kind: [`feature`](../skills/cross-execute/playbooks/feature.md), [`bug-fix`](../skills/cross-execute/playbooks/bug-fix.md), [`refactoring`](../skills/cross-execute/playbooks/refactoring.md) or [`prototype`](../skills/cross-execute/playbooks/prototype.md), all adapted from pstack.

A long Task may change builders after a passed check: a builder running out of room hands over, and a fresh one carries on in the same worktree and branch from its Handover note.

In `Hands-on`, a finished Task's pull request waits for you, and the Task is **in review**. Tasks that need it are built on top of it meanwhile. Your comments go into the same pull request, and once you merge it, the Task is merged into the Plan Branch and its pull requests on top catch up once.
