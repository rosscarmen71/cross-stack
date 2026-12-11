
### What a Judge's verdict leads to

![What each kind of Judge verdict leads to](images/judge-decision.svg)

A failure the run did not cause is an old problem, proven by the same failure on the commit the run started from: when the plan needs that part, the plan waits for it, and when it doesn't, the build goes on and the pull request lists it first as not checked.

Fixes have no limit. Each fix proves its cause first, a fix that did not help is undone and a fresh builder takes over with the list of what was tried, and no fix may repeat an earlier one. A Task asks you only at a dead end, while the other Tasks keep running.

A `fooled Check` still passed when the Judge broke a Non-negotiable on purpose, in a throwaway copy. It is made stricter, like a flaky Check is made reliable. Every change to an existing Check, other than wording only, goes to a fresh reviewer before anything relies on it. A rejected change is undone and redone by a fresh Verification Handler, and adds a line to the list of what was tried. A `needs-human` Check never stops a Task. The final verification waits for your yes to its picture.

At a Task's own verification and at the final verification, once every Check passes, the Judge also looks for cheating and tries at least two things the Checks did not, in a throwaway copy: a `cheat` or work that `fails at its job`, proven by a run, goes back to the fix loop like a `problem`, and a suspicion no run proves becomes one line under `Suspicions`.