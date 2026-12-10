---
date: 2026-12-09
request: How long can a GitHub comment be?
output-types: answer
scope: narrow
caller: you
---

## Part 1 (narrow): How long a GitHub comment can be
**TL;DR** A GitHub comment can hold 65,536 characters. Issue text and pull request text share the same limit.

### answer

**Answer:** 65,536 characters, for comments, issue text and pull request text alike. Longer text is refused when you post it.

Evidence:
**F1** · high: The body of a comment, an issue or a pull request is limited to 65,536 characters.
  _Why high: the maker's own docs, confirmed by GitHub staff._
  - [GitHub REST API docs: Issues](https://docs.github.com/en/rest/issues/issues) · primary · 2025-04
  - [GitHub Community: Maximum comment length](https://github.com/orgs/community/discussions/27190) · forum · 2023-02

Confidence: high. It would change if GitHub raised the limit.

**What this means for your decision**: Keep each comment under 65,536 characters, and split longer text. It rests on F1.
