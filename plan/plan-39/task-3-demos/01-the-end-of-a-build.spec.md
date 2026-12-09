# Spec: The end of a build

What `01-the-end-of-a-build.html` shows: the last message of a finished `/cross-execute` build, and the page its link opens.

## Behaviors

- **Given** a build whose final verification passed, **when** the Execution Agent wraps up, **then**, before the Plan Branch's worktree is removed, it runs `show-layer --no-open --record <the final verification's Run Record> --out <evidence folder of the folder the build was started from>/layer-view/plan-<id>.html` in that worktree.
- **Given** that page was written, **when** the report is shown to the user, **then** its last line is `See all your tests: <path>`, and the line before the link's paragraph gives the headline counts and says whether every problem was there before the plan.
- **Given** the final verification has `needs-human` items, **when** the report is written, **then** it says to open the page and say yes, or what to change, for each.
- **Given** the layer has no runner (a project not yet touched by `/cross-verification` after this plan), **when** the report is written, **then** there is no link, and one line says the picture will be there after the next `/cross-verification` run.

## Rules

- The link is a plain local path, so it opens from the chat.
- Nothing opens by itself. The user clicks the link.

## Examples

| Input | Expected output |
|-------|-----------------|
| Plan 39 built hands-off | The demo's message, ending `See all your tests: …/test/evidence/layer-view/plan-39.html` |

## Not shown in the demo

- The PR numbers and the 17 new Checks are made up. The other numbers are this project's real run of 2026-12-09.
