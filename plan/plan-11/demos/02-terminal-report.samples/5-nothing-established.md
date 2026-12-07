## Part 1 (narrow): Versioning Claude Code skill playbooks
**TL;DR** No established practice. The closest neighbour is giving prompt templates version numbers, but only a vendor and forum posts support it, so treat it as a hint.

### standards
Kind: THIN EVIDENCE · Level: in between

#### Schools of thought
None found. Searched: Anthropic docs, public plugin repos, prompt-engineering blogs and forums.

#### Closest neighbouring practice
These are neighbours, not the standard.

| Practice | Who | Holds when | Status | Confidence | Sources · newest |
|---|---|---|---|---|---|
| Version numbers for prompts (F1) | a prompt-tool vendor | prompts are shipped as packages | Emerging / hype | low | 2 · 2026-03 |
| Git history only (F2) | forum users | skills live in one repo | Minority | low | 1 · 2023-05 |

**Version numbers for prompts** · F1 · Emerging / hype · low
Some teams number their prompt templates the way libraries do, so that 2.0 warns of a breaking change. A prompt-tool vendor promotes it because people who install a prompt need to know when an update might break their setup. It holds when prompts are shipped as packages. The case against it is that numbering adds work nobody needs inside a single repo.
_Why low: only forum-level sources._
- [Version your prompts](https://example.com/vendor-post) · forum (vendor marketing) · vendor · 2026-03
- [Thread: prompt versions](https://example.com/thread-1) · forum · 2025-11

**Git history only** · F2 · Minority · low
Others say the repo's history already records every change. Forum users like it because it needs no extra step. It holds when skills live in one repo. The case against it is that someone who installed a copy can't see that history.
_Why low: one forum source, and it is stale._
- [Thread: do you version prompts?](https://example.com/thread-2) · forum · 2023-05 ⚠ stale

#### What would change this
- Official Anthropic guidance on versioning skills would settle this.

**What this means for your decision**: There is no standard to follow or break here, so no Finding is strong enough to recommend from. F1 and F2 are context only.

_Camp Challenger added 1 camp(s) (F2) · found 0 counter-claim(s)_
