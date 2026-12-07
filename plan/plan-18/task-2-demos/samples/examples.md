## Part 1 (narrow): How other teams merge pull requests
**TL;DR** Teams with small pull requests squash, and teams with long-lived branches keep every commit. Size explains the split better than team age or language.

### examples
Kind: SCHOOLS OF THOUGHT (2 camps)

#### Camp A — One commit per change

**F1** · medium: Sample team A moved from merge commits to squashing.
  _Why medium: practitioner sources only._
  - [Sample team A: why we squash](https://example.com/sample-team-a-why-we-squash) · practitioner (eng blog) · 2025-06
  - [Sample talk: a year of squashing](https://example.com/sample-talk-a-year-of-squashing) · practitioner (talk) · 2025-11

- **Relation:** a team of five with small pull requests, close to yours.

**What happened:** They could not tell from main what had shipped each week. After switching, they wrote release notes straight from the commit list. They still miss the detail on their few large changes.

#### Camp B — Keep the full record

**F2** · medium: Sample team B went back to merge commits after trying squash.
  _Why medium: practitioner sources only._
  - [Sample team B: keep your history](https://example.com/sample-team-b-keep-your-history) · practitioner (eng blog) · 2025-02
  - [Sample case study: long-lived branches](https://example.com/sample-case-study-long-lived-branches) · practitioner (case study) · 2024-09

- **Relation:** a larger team whose branches live for weeks, unlike yours.

**What happened:** A bug hid inside a squashed commit of about 2,000 lines, and finding it took two days. They switched back so that searches would end on small commits. Their main is now harder to skim.

**Pattern:** both teams wanted to trace problems quickly. Camp A (F1) had small pull requests and Camp B (F2) had large ones, and that is where they differ.

**What this means for your decision**: Your team looks like the one in F1, so its result is the better guide. It rests on F1 and F2.

_Camp Challenger found no missed camp_
