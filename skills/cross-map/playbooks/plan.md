# Plan

## When To Use

A part of the map is ready to plan, or everything is decided and this is one of the final plans.

## Steps

1. Read in full every ticket this plan comes from.
2. Open `../../cross-plan/SKILL.md` and follow it with the user, from its first step to its final approval. The Skill tool cannot start it. The user allowed this way in only for plan tickets on a map they started.
3. Give it the decisions as its starting point. Do not ask the user again about something the map already settled, unless `/cross-plan` finds a conflict.
4. In the plan's `context` section, add one line for every decision it came from:

   ```
   - [map] <ticket name>: <link>
   ```
5. If the map has an open Map PR, also add `- [order] The map's decisions wait in [<PR title>](<PR link>); merge it before building this plan.`
6. The ticket closes when the user approves the whole plan, which is when `/cross-plan` sets it to `approved`.

## Leaves Behind

* **Approved:** the plan's name and path as the answer. `Relied on` lists the same tickets as the plan's `[map]` lines.
* **Not approved yet:** the unfinished plan, and notes with its path and the step it stopped at. The next chat on this ticket goes on from there.

## Never

* Change anything in `../../cross-plan/`.
* Start `/cross-execute`.
