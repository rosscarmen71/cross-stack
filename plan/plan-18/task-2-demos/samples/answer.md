## Part 1 (narrow): Squash or merge commits for a team of four
**TL;DR** Squash. With small pull requests, one commit each keeps main easy to read and undo. Teams with long-lived branches have good reasons to choose differently.

### answer
Kind: SCHOOLS OF THOUGHT (2 camps)

**Answer:** Squash merge, because your pull requests are small and each does one thing. It rests on F1 and F2.

**Why:** With small pull requests, the commits inside one are mostly steps along the way, such as "fix typo". One commit per pull request means one line to read and one commit to undo. You lose little detail, because there was little to lose.

**Where camps differ:**
- **Camp A — One commit per change** would answer squash: main should read like a list of finished changes (F1).
- **Camp B — Keep the full record** would answer merge commits: small steps help you find the exact line that broke something (F2).

**Evidence:**

**F1** · high: Squash merging turns each pull request into one commit on main.
  _Why high: two independent sources agree, one of them primary._
  - [Sample host docs: merge methods](https://example.com/sample-host-docs-merge-methods) · primary (official docs) · 2026-03
  - [Sample team A: why we squash](https://example.com/sample-team-a-why-we-squash) · practitioner (eng blog) · 2025-06

**F2** · high: Merge commits keep every commit of a pull request on main.
  _Why high: two independent sources agree, one of them primary._
  - [Sample Git manual: merge](https://example.com/sample-git-manual-merge) · primary (official docs) · 2026-01
  - [Sample team B: keep your history](https://example.com/sample-team-b-keep-your-history) · practitioner (eng blog) · 2025-02

**Confidence:** high. It would change if your pull requests often passed about 400 changed lines.

**What this means for your decision**: Turn on squash merging, and keep pull requests small. It rests on F1 and F2.

_Camp Challenger found no missed camp_
