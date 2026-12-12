# Sub-plan: Long-waiting agents keep their memory for an hour

**plan-id:** 56  ·  **task-id:** 56.1  ·  **Date:** 2026-12-12  ·  **Status:** in progress


**depends-on:** none

**After this you can:** Run a build and read `1-hour memory extra` in its cost section, with less re-loaded money.

## Goal
`cross-execute-chef`, `cross-verification-chef` and `cross-execute-sub-chef` ask Claude Code for the 1-hour cache in their own frontmatter, and the meter's cost section shows what that costs and warns when it did not apply.

## Why
- **Why the user wants this:** Inherited from plan 56: the map "Faster, cheaper verification" wants verification cost and time cut with no lost catch; a third of the spend was agents re-reading their memory after waits.
- **Why this result:** waits of 5–60 minutes caused $48.56 of the $61.64 re-reading money in plans 6–11; re-priced per agent type, the 1-hour cache saves on these three and costs judges more.
- **Why this approach:** per-agent lines, because the global setting would move judges too and would override every agent's own line (research report "Subagents and the 1-hour cache").

## Out of scope
- Judges, helpers, the user's chat; any global setting or environment variable.
- The Handover (56.2) and the counts (56.3).

## Permissions
- Inherited from plan 56's Permissions.

## Final State
The three agent files carry `experimental:` / `cacheTtl: 1h`; `tools/meter`'s cost section has `1-hour memory extra $<x>` and, when none of the three agent types made a 1-hour write, `1-hour memory did not apply`.

### Final Verification
- `plan/plan-56/task-1-demos/01-cost-lines.spec.md`: the new cost-section lines in three cases (applied, not applied, a run with no long waits). Playbook: spec.
- Moments 1–3, 5 and 7 of `plan/plan-56/demos/01-a-runs-waits.html`.
- The frontmatter of the three files holds `experimental:` with `cacheTtl: 1h` and still parses (`name`, `model`, `hooks` unchanged); `cross-judge-chef` and `cross-runner-chef` hold no `cacheTtl`; `grep -r` finds no `subagentPromptCacheTtl`, `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`, `ENABLE_PROMPT_CACHING_1H` or `FORCE_PROMPT_CACHING_5M` in the stack.
- Builder Tests on fixture logs: 1-hour extra = 1-hour write tokens × (1-hour − 5-minute write price), per model; the warning appears exactly when none of the three agent types has a 1-hour write.

## Current Delta
- No `cacheTtl` in any `agents/*/AGENT.md`; the meter's cost section (plan 54) has no 1-hour extra line or warning.

## How 
- Plan 56 How: "Per-agent 1-hour cache" and "Meter lines" (the 1-hour extra and the warning only; wake-ups are 56.2).

### How out of scope
- Changing the meter's price table or its "re-loaded" definition.

## Context
- [research] Per-agent `cacheTtl` needs Claude Code 2.1.248+ and is ignored while the subscription draws on usage credits; the warning line makes that visible.

## Other Specs
- none
