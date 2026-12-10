# Plan: Tidy notes

**id:** 1  ·  **Date:** 2026-12-01  ·  **Status:** approved

## Goal
A new skill `/tidy-notes` sorts a meeting note into decisions, to-dos and ideas.

## Why
- **Why the user wants this:** the notes are hard to scan before a meeting.

## Out of scope
- Changing how notes are written.

## Final State
A new skill `/tidy-notes` sorts a meeting note into decisions, to-dos and ideas.

### Final Verification
- `/tidy-notes` sorts every line of a note file into three groups, **Decisions**, **To do** and **Ideas**, and keeps every line word for word. (skill run: /tidy-notes)
- When a note file is already tidy, `/tidy-notes` says so and changes nothing. (skill run: /tidy-notes)
- **Non-negotiable 1 · `/tidy-notes` never deletes a line.** **Verify by:** every line of the note before the run is in the note after it. (skill run: /tidy-notes)

## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/tidy-notes` | normal, hard, hold back | 0 | 3 | 1 | 4 | 8 |
| **Total** | | | | | **4** | **8** |

Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing.

## Current Delta
- There is no skill for notes today.

## What Changes From Before
- **A new skill for notes.**

## How 
- The skill lives in `.claude/skills/tidy-notes/SKILL.md`.

## Context
- [process] Written for a small team.

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 1.1 | Add /tidy-notes | type /tidy-notes on a note and get it sorted | `plan/plan-1/task-1.md` | `.claude/skills/tidy-notes/SKILL.md` |  | no |

### Road map evolution
