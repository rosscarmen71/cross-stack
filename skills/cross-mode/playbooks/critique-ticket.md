### Critique ticket

**A ticket is a request like any other.** `/cross-critique` wrote it as `../../cross-critique/playbooks/tickets.md` says. Read it, send it on by its kind, and close it with its PR.

**Read it.**

* **On GitHub:** `gh issue view <n> --json title,body,state,comments`, and its parent ticket the same way.
* **Without GitHub:** `critique/<nn>-<slug>/<file>.md` and the run's `00-parent.md`.
* **A closed ticket** (GitHub state `CLOSED`, or a first line `Status: closed`): say in one line that it is closed, and do nothing unless the user says they still want it.
* **A problem kept in a `private-<problem>.md` file** (a security risk on a public project): fix it. Its PR says only that it fixes a security problem found by `/cross-critique`, with no way to use it. On a public project, ask before pushing, because publishing it can't be undone.

**Its kind.**

* **❌ Broken:** follow `bug-fix.md`. Start from the ticket's "Proof". Its "Root cause" is a hypothesis: confirm it with runtime evidence before you trust it. Fix the places "The same mistake elsewhere" lists in the same PR.
* **💡 Could be better:** the matching row of `## Where Each Request Goes`: a change, something slow, or a tidy-up, by what the ticket asks.
* **🏗️ Badly designed:** say "Opening /cross-design on ticket #<n>…" and follow `/cross-design`. Once a design is agreed, build it as the matching job if the user asked for a fix, or offer to if they only asked about it.

**Closing it.**

* **On GitHub:** the PR's `## Why` says `Closes #<n>` with the ticket's title, so merging it closes the ticket.
* **In a `critique/` file:** the PR's `## Why` names the file. If the file is on the default branch, the same Job Branch changes its first line to `Status: closed`. If it is not, change that line in the user's folder once the user says the PR or branch is merged, and say so.
* **Without a GitHub remote,** the fix is committed on a local Job Branch, and you say why there is no PR, as `job-pr` "When" says.
