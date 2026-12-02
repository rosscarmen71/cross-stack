# Skill text

The `SKILL.md` files (`skills/cross-plan`, `skills/grill-what`, `skills/principle-*`) and templates an agent reads and follows.

## Sub-features

- Instructions present (Principles lines, Non-Negotiables, steps), and existing lines kept where a plan allows additions only.

## How to get to it (user POV)

Run the skill (`/cross-plan`, `/grill-what`); the agent behaves as the text says.

## Driving it with test/helpers/cdp.py

Not driven in a browser: the Checks read the text and compare it with the baseline copies in `test/fixtures/plan-2/baseline/`. A live run of a skill needs a person in the conversation, so it is not scripted.

## Gotchas

- Live conversational behavior (what the agent actually prints) is not proven by these Checks; the plan waives the dry run (🟡).
