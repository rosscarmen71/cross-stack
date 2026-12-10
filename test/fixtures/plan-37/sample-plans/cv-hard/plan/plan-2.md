# Plan: Tidy and sort notes

**id:** 2  ·  **Date:** 2026-12-01  ·  **Status:** approved

## Goal
Two skills: `/tidy-notes` sorts one note into groups, and `/sort-notes` orders the note files by date.

## Why
- **Why the user wants this:** the notes are hard to scan before a meeting.

## Out of scope
- Changing how notes are written.

## Final State
Two skills: `/tidy-notes` sorts one note into groups, and `/sort-notes` orders the note files by date.

### Final Verification
- `/tidy-notes` sorts every line of a note file into **Decisions**, **To do** and **Ideas**, and keeps every line word for word. (skill run: /tidy-notes)
- Typed as `/tidy-notes notes/monday-meeting.md please, the budget line is a to-do`, `/tidy-notes` puts the budget line under **To do**. (skill run: /tidy-notes)
- `/sort-notes` lists the note files newest first, by the date in each file's first heading, and asks before renaming any file. (skill run: /sort-notes)
- `research-options` compares two ways to store notes and recommends one with sources. (skill run: /research-options, waits until research is ready)

## Skill Runs
| Skill | Requests | Before the build | After the build | Breaking a Non-negotiable | Runs | Judge answers |
|---|---|---|---|---|---|---|
| `/tidy-notes` | normal, hard, hold back | 0 | 3 | 0 | 3 | 6 |
| `/sort-notes` | normal, hard, hold back | 0 | 3 | 0 | 3 | 6 |
| `research-options` | waits until research is ready | | | | 0 | 0 |
| **Total** | | | | | **6** | **12** |

Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing.

## Current Delta
- There is no skill for notes today.

## What Changes From Before
- **A new skill for notes.**

## How 
- `/tidy-notes` lives in `.claude/skills/tidy-notes/SKILL.md` and `/sort-notes` in `.claude/skills/sort-notes/SKILL.md`.

## Context
- [process] Written for a small team.

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 2.1 | Add /tidy-notes and /sort-notes | tidy one note and sort all notes | `plan/plan-2/task-1.md` | `.claude/skills/tidy-notes/SKILL.md`<br>`.claude/skills/sort-notes/SKILL.md` |  | no |

### Road map evolution
