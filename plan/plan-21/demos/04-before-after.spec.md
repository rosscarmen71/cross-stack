# Spec: Before and after

## Behaviors
- **Given** a plain chat, **when** the user asks "How do other apps do login?", **then** Claude gives a one-line offer of /cross-research and does not start it by itself.
- **Given** a plain chat, **when** the user asks "Build the plan in plan-19", **then** Claude gives a one-line offer of /cross-execute and does not start it by itself.
- **Given** a plain chat, **when** the user writes "run cross plan for a sharing feature", **then** /cross-plan opens.
- **Given** a plain chat, **when** the user asks "Make the Save button green", **then** Claude does it the normal way with no offer.
- **Given** /cross-plan is open, **when** step 1.1 is reached, **then** grill-what starts with no question.

## Rules
- The four ways in, and nothing else, as in `01-does-it-open.spec.md`.

## Examples
| Input | Expected output |
|-------|-----------------|
| "run cross plan for a sharing feature" | /cross-plan opens (today: the user is told to type it) |

## Not shown in the demo
- The "Today" column describes the settings as of 2026-12-08: /cross-plan and /cross-map can only be typed, and /cross-execute, /cross-verification, /cross-research, /cross-prototype, /cross-mode and the interviews can be started by Claude at any time.
