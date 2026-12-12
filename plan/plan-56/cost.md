# Cost of plan 56

Measured on 2026-12-12, at the end of the run · chats: `f54dfc8e-7868-4dae-a08f-9c36da44b96f` · prices in $ per million tokens (new in / out / cache read / 5-minute cache write / 1-hour cache write): Opus 5.5 4 / 20 / 0.2 / 5 / 8, Sonnet 5.5 2 / 10 / 0.1 / 2.5 / 4; any other model is `price unknown`.

## Summary

> 1 agent was still running when this was written: Execution Agent: Continue plan 56 build after handover. Its line counts what it had used so far.

**Total $19.18** · 15 agents · 0 test runs, 0.0 min

| Group | $ | Share |
|---|---:|---:|
| verification | $0.00 | 0% |
| building | $10.68 | 56% |
| running the run | $8.50 | 44% |

Re-loaded after waits: **$1.57** (8% of the total).

1-hour memory extra $0.00

1-hour memory did not apply (usage credits, an older Claude Code, or a 5-minute override)

Woke from a note: 0 · woke with no note: 0

Costliest 5 kinds of agent:

| Kind | Agents | $ |
|---|---:|---:|
| Builder | 7 | $10.68 |
| Execution Agent | 3 | $5.21 |
| Main chat | 1 | $1.82 |
| Sub-agent, git step | 4 | $1.47 |

Claude Code's own total: not recorded for these chats.
Full table: `plan/plan-56/cost.md`

## Every agent

| Agent | Group | Task | Model | New in (k) | Written to cache (k) | Read from cache (k) | Out (k) | $ | Working | Waiting | Re-loaded |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Main chat | running the run | — | Opus 5.5 | 0.1 | 97.0 | 3,507.5 | 16.9 | $1.82 | 2.6 min | 63.7 min | $0.04 |
| Execution Agent: Build plan 55 without verification | running the run | — | Opus 5.5 | 0.1 | 247.3 | 3,419.3 | 26.3 | $2.45 | 3.7 min | 20.0 min | $0.61 |
| Sub-agent, git step: Create plan 55's Plan Branch | running the run | — | Opus 5.5 | 0.0 | 37.5 | 137.5 | 1.9 | $0.25 | 0.2 min | 0.1 min | $0.00 |
| Builder: Build Task 55.1 | building | 55.1 | Opus 5.5 | 0.0 | 77.5 | 1,358.3 | 11.9 | $0.90 | 1.1 min | 0.9 min | $0.00 |
| Builder: Build Task 55.2 | building | 55.2 | Opus 5.5 | 0.1 | 127.0 | 3,958.7 | 28.3 | $1.99 | 3.7 min | 0.7 min | $0.00 |
| Builder: Build Task 55.3 | building | 55.3 | Opus 5.5 | 0.0 | 56.7 | 964.8 | 7.2 | $0.62 | 0.8 min | 0.5 min | $0.00 |
| Builder: Build Task 55.4 (no replay) | building | 55.4 | Opus 5.5 | 0.1 | 155.9 | 5,502.9 | 57.4 | $3.03 | 8.0 min | 3.3 min | $0.00 |
| Sub-agent, git step: Ship plan 55's Plan PR | running the run | — | Opus 5.5 | 0.0 | 56.5 | 612.0 | 6.5 | $0.53 | 0.9 min | 0.1 min | $0.00 |
| Execution Agent: Build plan 56 without verification | running the run | — | Opus 5.5 | 0.1 | 186.2 | 1,601.6 | 15.0 | $1.55 | 1.4 min | 26.1 min | $0.51 |
| Sub-agent, git step: E1: make Plan Branch 56 | running the run | — | Opus 5.5 | 0.0 | 22.9 | 153.6 | 1.6 | $0.18 | 0.2 min | 0.1 min | $0.00 |
| Builder: T1: Task 56.1 one-hour cache | building | 56.1 | Opus 5.5 | 0.1 | 127.6 | 4,776.2 | 23.9 | $2.07 | 11.9 min | 13.1 min | $0.00 |
| Builder: E3: write new words entry | building | — | Opus 5.5 | 0.0 | 29.7 | 335.5 | 2.6 | $0.27 | 0.2 min | 0.3 min | $0.00 |
| Execution Agent: Continue plan 56 build after handover · still running | running the run | — | Opus 5.5 | 0.0 | 156.9 | 1,101.3 | 10.6 | $1.22 | 1.7 min | 8.1 min | $0.41 |
| Builder: Build Task 56.2 (T2) | building | 56.2 | Opus 5.5 | 0.1 | 117.6 | 3,667.7 | 23.8 | $1.80 | 3.5 min | 3.3 min | $0.00 |
| Sub-agent, git step: Ship plan 56 (E2) | running the run | — | Opus 5.5 | 0.0 | 52.6 | 581.4 | 6.3 | $0.51 | 1.1 min | 0.2 min | $0.00 |
| **Total** | | | | 0.8 | 1,548.8 | 31,678.4 | 240.3 | **$19.18** | 41.0 min | 140.5 min | $1.57 |

Working is the time from an agent's first request to its last answer, less its waiting. Waiting is the time between each answer and the agent's next request. Re-loaded is the dollars of cache writes in the first answer after a gap of more than 5 minutes.

## Every test run (Verification Layer)

No test runs: no Verification Layer command was found in the logs.
