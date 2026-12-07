# Spec: Recording of two unfinished plans changing the same Check

## Behaviors
- **Given** the recording, **when** you watch it, **then** it shows three cases in order: the changes contradict and you are asked while plan B is being written, the changes fit together, and a clash found only at merge. The behaviors themselves are in `10-two-plans-collide.spec.md`.

## Rules
- The recording is of the prototype `10-two-plans-collide.html`. If they differ, the prototype and its spec are right.

## Examples
| Input | Expected output |
|-------|-----------------|
| Play `11-two-plans-collide.webm` | 75 seconds, 14 captioned steps, no sound |

## Not shown in the demo
- The pace is set for reading, not a timing requirement.
