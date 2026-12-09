# Sub-plan: <title>

**plan-id:** <plan id>  ·  **task-id:** <task id>  ·  **Date:** <YYYY-MM-DD>  ·  **Status:** <string status>

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** <list task-ids>

**After this you can:** <one line on what the user can use or see once this Task is done>

**Worth attacking:** <only when the Task had serious alternatives and is hard to change later: one line on why; otherwise leave this line out>


## Goal
<one or two sentences>

## Why
- **Why the user wants this:** <reason>
- **Why this result:** <reason>
- **Why this approach:** <reason>

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- <item>

## Permissions
- <rule>

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
<description>

### Final Verification
- <spec> or <rule> or <demo> etc.
- <spec> or <rule> or <demo> etc.
- ...



## Current Delta
- <difference> or <image> or <video> or <path> or <code_segment> etc.
- <difference> or <image> or <video> or <path> or <code_segment> etc.
- ...



## How 
- <item> or <specification> or <rule> etc.
- ...

### How out of scope
- <item> or <specification> or <rule> etc.
- <item> or <specification> or <rule> etc.
- ...



## Context
- [<tag>] <text>

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- <item> or <rule>
- <item> or <rule>
- ...