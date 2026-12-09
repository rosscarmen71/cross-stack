---
status: accepted
---

# Doors are locked, and opened by reading their instructions

Every door sets Claude Code's `disable-model-invocation: true`, so Claude cannot start it by itself and its description leaves Claude's context. When the user names a door in words, says yes to an offer, or a step of an open door names it, Claude opens it by reading its `SKILL.md`, as `/cross-map` already did for `/cross-plan` and [ADR 0011](0011-best-options-reads-arena-and-interrogate-and-proves-attacks-with-evidence.md) for `/arena`. One always-loaded rules file, `rules/cross-doors.md`, lists the doors and says when to offer them, and a test fails for any skill not sorted into it.

## Considered Options

- **A written rule only.** No lock, so the old "Use when…" descriptions and Claude's own judgment could still start a door now and then.
- **The lock, plus a hook that checks the user's last message before a door's file is read.** No slips at all, but it would misread some real yeses ("sure, go ahead") and refuse them, and it is much more to build and keep working.
