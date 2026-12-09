# Spec: The tour and the words

1. A plan with a `## New Words And Decisions` section, or a How bullet starting `New words, waiting in this plan`, gets one unlabeled words entry. The final verification waits for it. Its commit is `docs(<plan id>): new words and decisions`.
2. A plan with neither gets no words entry, and its Plan PR has no `## New words and decisions` part.
3. Record numbers follow rule 17 of `../demos/01-prs-you-can-review.spec.md`, counting the freshly fetched start branch and every other Plan Branch on the remote, PR open or not.
4. Before the Plan PR opens, and in `merge.md` whenever the start branch is taken in, a clashing number moves to the next free one in one `renumber` commit, every link to it is updated, and the Plan PR's `## Changed since you approved` says so.
5. The Plan PR's head is `cross/plan-<id>`, its title is `<plan id> <type>(<scope>): <plan title in plain words>`, its parts are those of rule 19, and it passed the PR Review first.
6. `## The tour` has one row per Task PR (and per `a`/`b` part), each with its link, a picture and one line.

| Practice run 2 | Expected |
|---|---|
| `main` ends at 0043, plan B's Plan Branch adds 0044, plan A's words entry runs | plan A's record is 0045 |
| plans A and B number at the same moment and both take 0044, and B is merged first | plan A's record moves to 0045 in one commit, and its tour says so |
