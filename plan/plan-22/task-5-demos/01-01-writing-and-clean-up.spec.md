# Spec: Task 22.5 · Writing and code clean-up

## Behaviors
- **Given** the stack installed from the README with this Task built, **when** the user does: /no-comments skills/cross-map/trackers/github.md, **then** `comment-sicko` lists comments that only cover for unclear code, and the code is fixed instead.
- **Given** the stack installed from the README with this Task built, **when** the user does: /blast-radius of moving blast-radius out of third-party, **then** What could break elsewhere, such as the README's install loop, and the one fact proved by running it.

## Rules
- `agents/comment-sicko/AGENT.md` exists and the README's install steps link it (NN7). It reads commits itself and names no `why`.
- `no-comments` and `blast-radius` have `disable-model-invocation: true`. `unslop`, `technical-writing` and `benchmark-checklist` don't.
- `skills/blast-radius/` exists, `skills/third-party/pstack/blast-radius/` doesn't, and `blast-radius` keeps its quick look at PRs and commits in place of `why`.
- A fresh agent finds 0 missing and 0 partial behaviors against pstack 0.15.36 (NN1). No Cursor-only or left-out name remains (NN2).

## Examples
| Input | Expected output |
|-------|-----------------|
| /no-comments skills/cross-map/trackers/github.md | `comment-sicko` lists comments that only cover for unclear code, and the code is fixed instead. |
| /blast-radius of moving blast-radius out of third-party | What could break elsewhere, such as the README's install loop, and the one fact proved by running it. |

## Not shown in the demo
- The answers are shortened. Real ones are longer.
- The comparison with pstack, behavior by behavior, which a fresh agent does.
