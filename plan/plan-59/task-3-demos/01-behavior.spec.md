# Spec: Each job's Catch Proof

## Behaviors
- **Given** the `task` breaks, **when** the proof runs, **then** each break 3 times per model; on a disagreement 2 more per model.
- **Given** Sonnet catches every break at least as often and costs 44% less per answer, **when** the section is written, **then** result `sonnet high`.
- **Given** Sonnet catches every break but costs 15% less, **when** the section is written, **then** result `opus medium · not 25% cheaper (15%)`.
- **Given** a running total of $380 and a next run estimated at $25, **when** the tool is about to start it, **then** it stops and asks: go on (estimate) or keep the rest on Opus.

## Rules
- Every rule of plan 59's `how` that applies to this Task holds.

## Examples
| Input | Expected output |
|-------|-----------------|
| Opus 0/3 on a planted break | row "not counted: Opus never caught it" |
| fooled boards Check Opus 3/5, Sonnet 3/5 | ✓ at least as often |

## Not shown in the demo
- n/a
