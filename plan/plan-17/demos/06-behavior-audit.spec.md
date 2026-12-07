# Spec: Behavior audit of the 32 copied skills

## Behaviors
- **Given** the 32 skills in Cross_Skills that were copied from pstack (`why`, `architect`, `create-verification-skill`, `arena`, `tdd`, `maintain-verification-skill`, `interrogate`, `in-your-own-words` and the 24 `principle-*` skills found in both), **when** each behavior of the pstack original is looked for in the adapted skill, **then** every behavior is found: no row is `missing` or `partial`.
- **Given** a behavior marked `cursor` (inherently Cursor-only, such as reading a `.mdc` rule or the `mcps/` folder), **when** the adapted skill is read, **then** it does the same job with Claude Code's equivalent (adaptation rule 1).
- **Given** a skill that names another skill (for example `principle-explain-the-number` names `benchmark-checklist`), **when** the plan is done, **then** the named skill exists, so the behavior is no longer `partial`.

## Rules
- The audit baseline is the file `plan/plan-17/demos/06-behavior-audit.html` as of 2026-12-03: 208 behaviors across 32 skills (148 kept, 17 partial, 32 missing, 3 cursor, 8 added).
- A behavior counts as kept only if it can be found in the adapted skill, reworded or not.
- Behaviors the pstack text itself never had are not part of the audit; some pstack principles are already short in pstack.

## Examples
| Input | Expected output |
|-------|-----------------|
| `why` after the plan | parallel investigators per evidence source, confidence tiers (Direct / Supported / Inferred / Speculative / Unknown), a synthesizer that spot-checks citations, Preserve / Change / Avoid / Risk: all `kept` |
| `architect` after the plan | the usage-first sketch, multi-model design by default, all 8 red-flag checks, the rationale with alternatives, and the implement-and-scrap loop: all `kept` |
| `principle-fix-root-causes` after the plan | includes "suspect saved state (config, caches, lock files) when a failure appears only after a restart" |

## Not shown in the demo
- The behavior list was drawn up by an agent reading both versions; a Verification Handler re-derives it from the pstack originals rather than trusting this list.
- `arena`'s cross-family judge is marked partial because an all-Claude model pool has no other family, so it is skipped today. After the plan, Opus, Sonnet and Haiku count as different families and the judge runs.
- Of the 8 `added` rows, the 6 auto-start rows stay and the 2 that tell the agent to read `claude-code.md` first are removed. Claude can start every adapted skill on its own except `poteto-mode`, which runs only when typed, and the principles, which keep `disable-model-invocation: true` (`principle-separate-before-serializing-shared-state` stays without it).
