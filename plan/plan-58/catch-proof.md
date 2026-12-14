# Catch Proof: PR Review on Sonnet

**plan-id:** 58  ·  **task-id:** 58.4  ·  **Date:** 2026-12-13

## Result
Not run. The user chose on 2026-12-13 to skip it: it would cost about 60 paid review agents.

PR Review stays on Opus. The `Model: scripted jobs` row of the Run Settings says so.

## What it would run
- Caught Breaks: every past `Broken:` line in the saved `pr-review.md` files of cross-stack and Evonics_Gym, plus one planted break for each rule of the PR template's `## Never OK` that no saved one reaches.
- Each Caught Break is reviewed 3 times on Opus and 3 times on Sonnet. Where the two models disagree, 5 times each.
- Sonnet may take PR Review only if it catches every Caught Break at least as often as Opus.

## Table
| Caught Break | Source | Rule | Opus catches | Sonnet catches | Verdict |
|---|---|---|---|---|---|
| | | | | | |
