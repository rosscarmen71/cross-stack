---
status: superseded by ADR-0030
---

# /cross-verification keeps a Seam Map and weighs its decisions in two tiers

`/cross-verification` names the project's modules and `Seams` itself, in a `Seam Map` kept in the `Verification Layer`, built on the first run and updated on every run, and follows the `Design` from `/cross-design` once one exists; it does not wait for one. Its decisions go through a pstack-style weighing in two tiers: the layer's structure on a fresh project and the `Seam Map` use the `/best-options` fan-out, while how each `Check` reaches the code and how a disputed `Check` is fixed use `/weigh-options`, a light, generic skill with no sub-agents that any cross skill can call with its own rubric. In the big tier, `/cross-verification` runs `/best-options` and then `/weigh-options` on what it returns, so `/best-options` stays unchanged. The `Seam Map`'s modules are the `Layer View`'s `Areas`. Playbook choice and batching stay fixed rules. Existing `Checks` are brought up to plain-words messages and honest errors, but are not rewritten to test at seams.

## Considered Options

- **Take modules and seams only from `/cross-design`.** Plan 8, which defines it, has not been written yet, so the layer would have nothing to build on.
- **Run `/best-options` for every decision.** It spawns several agents per decision; most decisions inside a run are small.
- **Rewrite every existing `Check` to test at a seam.** A large job with no new requirement behind it; the view's trust depends on rules 2 and 4, which are cheap to apply.
