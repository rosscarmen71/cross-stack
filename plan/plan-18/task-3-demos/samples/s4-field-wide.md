## Part 1 (broad): Best practices in HTTP API design
**TL;DR** Error formats and paging are settled. Versioning and overall style are not, and depend on who calls your API. Designing for AI agents is too new to call.

### best-practices
Kind: FIELD (5 areas: 2 CONSENSUS · 2 SCHOOLS OF THOUGHT · 1 EMERGING) · Level: field

#### Error format
Kind: CONSENSUS

Return errors in one standard shape (F1).
- **Who:** Sample standards group, Sample retail team
- **Observed at:** public and internal APIs
- **Date:** 2024–2025
- **Confidence:** high, two independent sources and one primary

**Why:** Callers can then handle every error with the same code. The standard shape is short, and common frameworks already support it.

#### Paging
Kind: CONSENSUS

Use a cursor for long or changing lists (F2).
- **Who:** Sample payments team, Sample code host
- **Observed at:** APIs with large lists
- **Date:** 2024–2026
- **Confidence:** high, two independent sources and one primary

**Why:** Page numbers skip or repeat items when the list changes between calls. A cursor marks the exact place to continue from.

#### Versioning
Kind: SCHOOLS OF THOUGHT (2 camps)

- **Camp A — Version in the address**, such as `/v1` (F3)
- **Camp B — Version by date in a header** (F4)

- **Who:** Sample cloud team (A), Sample payments team (B)
- **Observed at:** large public APIs
- **Date:** 2024–2026
- **Confidence:** high, each camp has two independent sources

**Why:** A version in the address is easy to see and test, but each new one is a second API to maintain. A dated header lets every caller upgrade alone, but it hides the version from view.

**Decision rule:** if you expect fewer than 1 breaking change a year → Camp A; if you expect 1 or more → Camp B
**Why:** How often you break callers decides whether the extra machinery of dated versions pays off.

#### Style
Kind: SCHOOLS OF THOUGHT (2 camps)

- **Camp A — Resources over HTTP (REST)** (F5)
- **Camp B — One flexible query endpoint (GraphQL)** (F6)

- **Who:** Sample cloud team (A), Sample social app team (B)
- **Observed at:** public APIs (A), apps with many screens (B)
- **Date:** 2024–2025
- **Confidence:** medium, practitioner sources only

**Why:** REST works with ordinary web caching and tools. GraphQL lets each screen ask for exactly the fields it needs, at the price of harder caching.

**Decision rule:** if 2 or fewer apps of your own call the API → Camp A; if 3 or more with different screens do → Camp B
**Why:** The more different callers you have, the more a fixed response shape gets in their way.

#### APIs for AI agents
Kind: EMERGING

Describe each endpoint so an AI agent can choose and call it (F7).
- **Who:** Sample agent tools team
- **Observed at:** one early product
- **Date:** 2026
- **Confidence:** low, a single source

**Why:** Very few teams have reported results yet. The tools also change every few months, so no approach has had time to prove itself.

**Findings:**

**F1** · high: One standard error shape is widely used.
  _Why high: two independent sources agree, one of them primary._
  - [Sample standard: problem details](https://example.com/sample-standard-problem-details) · primary (standard body) · 2024-07
  - [Sample retail API guide](https://example.com/sample-retail-api-guide) · practitioner (guide) · 2025-04

**F2** · high: Cursors stay correct when a list changes.
  _Why high: two independent sources agree, one of them primary._
  - [Sample payments docs: paging](https://example.com/sample-payments-docs-paging) · primary (official docs) · 2026-02
  - [Sample code host blog: cursors](https://example.com/sample-code-host-blog-cursors) · practitioner (eng blog) · 2024-11

**F3** · high: Versions in the address are easy to see and route.
  _Why high: two independent sources agree, one of them primary._
  - [Sample cloud API guide](https://example.com/sample-cloud-api-guide) · primary (official docs) · 2025-10
  - [Sample API book](https://example.com/sample-api-book) · practitioner (book) · 2024-03

**F4** · high: Dated versions let each caller upgrade alone.
  _Why high: two independent sources agree, one of them primary._
  - [Sample versioning reference](https://example.com/sample-versioning-reference) · primary (official docs) · 2026-01
  - [Sample talk: dated versions](https://example.com/sample-talk-dated-versions) · practitioner (talk) · 2024-09

**F5** · medium: REST fits web caching and tools.
  _Why medium: practitioner sources only._
  - [Sample REST case study](https://example.com/sample-rest-case-study) · practitioner (case study) · 2025-05
  - [Sample caching blog](https://example.com/sample-caching-blog) · practitioner (eng blog) · 2024-08

**F6** · medium: GraphQL suits apps with many different screens.
  _Why medium: practitioner sources only._
  - [Sample social app blog](https://example.com/sample-social-app-blog) · practitioner (eng blog) · 2025-02
  - [Sample mobile talk: one endpoint](https://example.com/sample-mobile-talk-one-endpoint) · practitioner (talk) · 2024-12

**F7** · low: Some teams now describe endpoints for AI agents.
  _Why low: a single source on a new topic._
  - [Sample agent tools blog](https://example.com/sample-agent-tools-blog) · practitioner (eng blog) · 2026-06

**Map of the field**
- Camps: version in the address (Sample cloud team) · dated versions (Sample payments team) · REST (Sample cloud team) · GraphQL (Sample social app team)
- Key sources: F1, F2, F4
- Open debates: how to version · REST or GraphQL · how to design for AI agents

_Camp Challenger added 1 camp(s) (F6) · found 0 counter-claim(s)_
