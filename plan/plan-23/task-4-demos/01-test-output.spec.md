# Spec: Catch skills added later

## Behaviors
- **Given** every skill and agent has the line, **when** the test runs, **then** it passes.
- **Given** a skill and an agent without the line, **when** the test runs, **then** it fails and names both files.
- **Given** the line is more than 15 lines below the frontmatter, **then** it counts as missing.

## Rules
- Principles are skipped, and fail the test if they read it.

## Not shown in the demo
- The exact output wording may differ.
