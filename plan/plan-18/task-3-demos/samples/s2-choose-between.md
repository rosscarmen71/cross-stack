## Part 1 (narrow): Redis or Postgres for a small job queue
**TL;DR** Use Postgres. At about 1,000 jobs a day, a second system adds work and no benefit you would notice.

### best-practices
Kind: SCHOOLS OF THOUGHT (2 camps) · Level: decision

#### Camp A — Use the database you already run
- **Who:** Sample job library team, Sample small SaaS team (F1)
- **Premise:** one system is easier to run than two
- **Wins when:** under 100,000 jobs a day and Postgres already runs
- **Costs:** heavy queues slow the main database
- **Observed at:** small teams with one database
- **Date:** 2024–2026
- **Confidence:** high, two independent sources and one primary

**How it works:** Each job is a row in a table. A worker claims one with `FOR UPDATE SKIP LOCKED`, so two workers never take the same job.

**The case for it:** The job and the data it needs are saved together, or not at all. You never get a welcome email for an account that failed to save. There is also nothing new to back up.

#### Camp B — Use a separate queue
- **Who:** Sample queue library team, Sample marketplace team (F2)
- **Premise:** a queue is a different kind of load from a database
- **Wins when:** 100,000 jobs a day or more
- **Costs:** another service to run, watch and back up
- **Observed at:** larger apps with many workers
- **Date:** 2024–2025
- **Confidence:** high, two independent sources and one primary

**How it works:** The app adds jobs to a Redis list, and separate workers take them off. A library such as Sidekiq adds retries and a dashboard.

**The case for it:** Queues write and delete constantly. Keeping that away from your main database means a busy queue never slows down your users. You also get years of ready-made tools.

**Consensus across camps:** every job must be safe to run twice (F1, F2).
**Why:** Workers crash halfway through, whatever the queue is built on. The job is then picked up again.

**Decision rule:** if under 100,000 jobs a day and Postgres already runs → Camp A; if 100,000 a day or more → Camp B
**Why:** Volume decides when the queue starts competing with your app for the database.

**Recommendation for your case:** Postgres (Camp A). Confidence: high. It rests on F1 and F2.
**Why:** You run about 1,000 jobs a day, roughly 1% of where the camps part ways. Redis would be one more service to look after on your only server.

**Findings:**

**F1** · high: A Postgres table works as a job queue at small and medium volume.
  _Why high: two independent sources agree, one of them primary._
  - [Sample Postgres docs: SKIP LOCKED](https://example.com/sample-postgres-docs-skip-locked) · primary (official docs) · 2026-01
  - [Sample SaaS blog: our queue is a table](https://example.com/sample-saas-blog-our-queue-is-a-table) · practitioner (eng blog) · 2025-03

**F2** · high: A separate queue keeps heavy job traffic off the main database.
  _Why high: two independent sources agree, one of them primary._
  - [Sample queue docs: scaling](https://example.com/sample-queue-docs-scaling) · primary (official docs) · 2025-08
  - [Sample marketplace talk: moving jobs out](https://example.com/sample-marketplace-talk-moving-jobs-out) · practitioner (talk) · 2024-06

**What this means for your decision**: Start with a Postgres table, and look again at 100,000 jobs a day. It rests on F1 and F2.

_Camp Challenger found no missed camp_
