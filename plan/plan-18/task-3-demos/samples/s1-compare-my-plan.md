## Part 1 (narrow): How services should retry failed calls
**TL;DR** Your plan diverges on two points: the fixed delay, and retrying every error. Practice splits into two camps on circuit breakers, and yours is fine at your size.

### best-practices
Kind: SCHOOLS OF THOUGHT (2 camps) · Level: decision

#### Camp A — Back off and spread out
- **Who:** Sample cloud SDK team, Sample payments team (F1)
- **Premise:** waiting longer each time gives a struggling service room to recover
- **Wins when:** up to 3 services call the same one
- **Costs:** slower recovery from a very short failure
- **Observed at:** client libraries with many users
- **Date:** 2024–2026
- **Confidence:** high, two independent sources and one primary

**How it works:** Each retry waits about twice as long as the last, plus a small random amount. A failed call tries again after about 1 s, 2 s and 4 s, then stops.

**The case for it:** When a service fails, every caller notices at once. With a fixed delay they all come back at once too, and knock it over again. Random, growing waits spread them out.

#### Camp B — Limit retries across the whole system
- **Who:** Sample service mesh team, Sample streaming team (F2)
- **Premise:** retries multiply when services call each other
- **Wins when:** more than 3 services call each other in a chain
- **Costs:** more parts to run and tune
- **Observed at:** systems with 10 or more services
- **Date:** 2024–2025
- **Confidence:** high, two independent sources and one primary

**How it works:** A circuit breaker stops calling a service that keeps failing, for example for 30 s after 5 failures in a row. A retry budget also caps retries at a share of traffic, such as 10%.

**The case for it:** Backing off helps one caller behave. It does not stop five layers from each retrying three times, which turns 1 failed call into 243. Only a limit across the system does.

**Consensus across camps:** retry only errors that may pass, such as timeouts, 429 and 503, and make repeated writes safe (F3).
**Why:** Repeating a request that was invalid fails the same way again. Repeating a payment that is not protected can charge someone twice.

**Decision rule:** if 3 or fewer services call each other → Camp A; if more than 3 call each other in a chain → Camp B
**Why:** The number of layers decides how far retries multiply. With few layers, backing off is enough.

#### Your plan vs. practice

| Your choice | Closest camp | Verdict | Why (sources) | What to do |
|---|---|---|---|---|
| 5 retries, 1 s apart | Camp A | diverges | Both camps avoid fixed delays (F1, F2) | Wait about 1 s, 2 s, 4 s, then stop |
| Idempotency keys on writes | Both | aligned | Matches the consensus (F3) | Keep it |
| No circuit breaker | Camp A | contested | Camp B adds one (F2), Camp A does not need it (F1) | Leave it out until more than 3 services are chained |
| Retry every error | None | diverges | Both retry only passing errors (F3) | Retry timeouts, 429 and 503 only |
| Log retries to an audit table | None | not covered | No source discusses it | Your choice |

**Findings:**

**F1** · high: Growing, randomised delays stop callers from retrying together.
  _Why high: two independent sources agree, one of them primary._
  - [Sample SDK docs: retries](https://example.com/sample-sdk-docs-retries) · primary (official docs) · 2026-02
  - [Sample payments blog: backoff](https://example.com/sample-payments-blog-backoff) · practitioner (eng blog) · 2024-10

**F2** · high: Circuit breakers and retry budgets limit retry storms between services.
  _Why high: two independent sources agree, one of them primary._
  - [Sample mesh docs: circuit breaking](https://example.com/sample-mesh-docs-circuit-breaking) · primary (official docs) · 2025-09
  - [Sample streaming talk: retry storms](https://example.com/sample-streaming-talk-retry-storms) · practitioner (talk) · 2024-05

**F3** · high: Only passing errors are retried, and repeated writes must be safe.
  _Why high: two independent sources agree, one of them primary._
  - [Sample API docs: idempotent requests](https://example.com/sample-api-docs-idempotent-requests) · primary (official docs) · 2026-04
  - [Sample reliability book: retries](https://example.com/sample-reliability-book-retries) · practitioner (book) · 2025-01

**What this means for your decision**: Change the delay and the list of errors you retry, and keep the rest. It rests on F1, F2 and F3.

_Camp Challenger found no missed camp_
