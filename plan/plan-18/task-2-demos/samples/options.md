## Part 1 (narrow): Squash or merge commits for a team of four
**TL;DR** Two options fit, and each belongs to a different camp. Squash suits your small pull requests.

### options
Kind: SCHOOLS OF THOUGHT (2 camps)

**F1** · high: Squash merging turns each pull request into one commit on main.
  _Why high: two independent sources agree, one of them primary._
  - [Sample host docs: merge methods](https://example.com/sample-host-docs-merge-methods) · primary (official docs) · 2026-03
  - [Sample team A: why we squash](https://example.com/sample-team-a-why-we-squash) · practitioner (eng blog) · 2025-06

**F2** · high: Merge commits keep every commit of a pull request on main.
  _Why high: two independent sources agree, one of them primary._
  - [Sample Git manual: merge](https://example.com/sample-git-manual-merge) · primary (official docs) · 2026-01
  - [Sample team B: keep your history](https://example.com/sample-team-b-keep-your-history) · practitioner (eng blog) · 2025-02

| Option | Camp | Undo a change | Detail kept | Findings |
|---|---|---|---|---|
| A. Squash merge | Camp A | 1 commit | Pull request only | F1 |
| B. Merge commit | Camp B | 1 merge, with an extra flag | Every commit | F2 |

#### Camp A — One commit per change
**How it works:** The host combines all commits of a pull request into one when you merge. A pull request with 7 commits lands on main as 1.

**The case for it:** People read main far more often than they write to it. A list of finished changes tells them what happened without the false starts.

#### Camp B — Keep the full record
**How it works:** Git adds one merge commit that joins the branch to main. A pull request with 7 commits adds all 7, plus the merge.

**The case for it:** Detail thrown away cannot be recovered later. When a bug appears, a search through small commits can point at a 10-line change instead of a 500-line one.

**Decision rule:** if most pull requests are under 400 changed lines → Camp A; if most are 400 lines or more → Camp B
**Why:** Size decides how much detail a squash throws away. In a small pull request there is little to lose.

**Recommendation: A. Squash merge**. Your pull requests are small, so you gain a readable main and lose little detail. It rests on F1 and F2.

**What this means for your decision**: Choose squash merging for this repository. It rests on F1 and F2.

_Camp Challenger found no missed camp_
