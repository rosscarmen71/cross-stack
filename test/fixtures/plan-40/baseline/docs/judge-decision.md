
### What a Judge's verdict leads to

![What each kind of Judge verdict leads to](images/judge-decision.svg)

Each verification point gets a fixed number of fix attempts (3 by default), and no attempt may repeat an earlier one. A Task that is stuck stops and waits for you, while the other Tasks keep running.

A `fooled Check` still passed when the Judge broke a Non-negotiable on purpose, in a throwaway copy. It is made stricter, like a flaky Check is made reliable. Every change to an existing Check, other than wording only, goes to a fresh reviewer before anything relies on it. A rejected change is undone and redone by a fresh Verification Handler, and uses one fix attempt. A `needs-human` Check never stops a Task. The final verification waits for your yes to its picture.