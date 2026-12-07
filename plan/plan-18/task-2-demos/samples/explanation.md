## Part 1 (narrow): Why teams disagree on whether squashing makes bugs easier to find
**TL;DR** They look for bugs in different ways. One side undoes whole changes, and the other searches for the exact step.

### explanation
Kind: SCHOOLS OF THOUGHT (2 camps)

**Finding:** Experienced teams give opposite answers on whether squashing helps you find bugs.

**F1** · high: Squash merging turns each pull request into one commit on main.
  _Why high: two independent sources agree, one of them primary._
  - [Sample host docs: merge methods](https://example.com/sample-host-docs-merge-methods) · primary (official docs) · 2026-03
  - [Sample team A: why we squash](https://example.com/sample-team-a-why-we-squash) · practitioner (eng blog) · 2025-06

**F2** · high: Merge commits keep every commit of a pull request on main.
  _Why high: two independent sources agree, one of them primary._
  - [Sample Git manual: merge](https://example.com/sample-git-manual-merge) · primary (official docs) · 2026-01
  - [Sample team B: keep your history](https://example.com/sample-team-b-keep-your-history) · practitioner (eng blog) · 2025-02

#### Camp A — Undo first (held by Sample team A)
1. Each pull request is one commit on main (F1).
2. So a bad release can be traced to one pull request (F1).
3. So undoing one commit removes the bug (F1).

**In plain words:** This side wants the product working again as fast as possible. If Tuesday's change broke login, they undo Tuesday's commit and study it later.

#### Camp B — Find the exact step (held by Sample team B)
1. Every small commit stays on main (F2).
2. So a search can stop at a single small commit (F2).
3. So the cause is already narrowed down to a few lines (F2).

**In plain words:** This side wants to know the cause. A search that ends on a 10-line commit almost explains the bug by itself.

**Where they disagree:** at step 2, on whether a whole pull request is a small enough place to look.

**Best supported:** unsettled. Both chains hold, for different sizes of pull request (F1, F2).

**So what:** with small pull requests, both sides end up looking at about the same amount of code.

**What this means for your decision**: Finding bugs is not a reason to avoid squashing while pull requests stay small. It rests on F1 and F2.

_Camp Challenger found no missed camp_
