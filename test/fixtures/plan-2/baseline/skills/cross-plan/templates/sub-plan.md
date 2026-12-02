# Sub-plan: <title>

**plan-id:** <plan id>  ·  **task-id:** <task id>  ·  **Date:** <YYYY-MM-DD>  ·  **Status:** <string status>

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** <list task-ids>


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



## Other Specs
- <item> or <rule>
- <item> or <rule>
- ...