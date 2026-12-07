## Part 1 (narrow): Squash or merge commits for a team of four
**TL;DR** The choice comes from two different ideas of what history is for. Both agree that main must always work.

### principles
Kind: SCHOOLS OF THOUGHT (2 camps)

#### Camp A — History is for readers
- **Who:** Sample team A
- **Wins when:** pull requests are small and many people read main

**F1** · high: Squash merging turns each pull request into one commit on main.
  _Why high: two independent sources agree, one of them primary._
  - [Sample host docs: merge methods](https://example.com/sample-host-docs-merge-methods) · primary (official docs) · 2026-03
  - [Sample team A: why we squash](https://example.com/sample-team-a-why-we-squash) · practitioner (eng blog) · 2025-06

- **Rule:** main should read as a list of finished changes (F1).
- **Why it holds:** readers look for what changed, not how the author got there (F1).

**In plain words:** Think of a published book, not its drafts. A reader who sees "Add login" learns more than one who sees "wip", "fix" and "fix again".

#### Camp B — History is a record
- **Who:** Sample team B
- **Wins when:** branches are large or live for weeks

**F2** · high: Merge commits keep every commit of a pull request on main.
  _Why high: two independent sources agree, one of them primary._
  - [Sample Git manual: merge](https://example.com/sample-git-manual-merge) · primary (official docs) · 2026-01
  - [Sample team B: keep your history](https://example.com/sample-team-b-keep-your-history) · practitioner (eng blog) · 2025-02

- **Rule:** never throw away a step you may need later (F2).
- **Why it holds:** a small step is easier to blame for a bug than a large one (F2).

**In plain words:** Think of a lab notebook. Every step stays, even the failed ones, because you cannot know today which one will explain next month's bug.

**Consensus across camps:** main must always build, whichever way changes reach it (F1, F2).
**Why:** Both camps use history to find and undo problems. Neither can do that if main was already broken.

**Bearing on the request:** F1 bears most, because a team of four with small pull requests mainly needs a readable main.

**What this means for your decision**: Follow the reader-first idea while your pull requests stay small. It rests on F1 and F2.

_Camp Challenger found no missed camp_
