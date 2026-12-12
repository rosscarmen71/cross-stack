# Spec: The judge's order

## Behaviors
- **Given** a whole-layer run is still going, **when** an `F` appears in its output, **then** the judge starts no break and no try beyond the Checks.
- **Given** the layer run ended with a failure that is not a proven old `needed: no` problem, **when** the judge writes its verdict, **then** `Breaks: skipped: a Check failed` and `Beyond the Checks: skipped: a Check failed`.
- **Given** every failure left is a proven old `needed: no` problem, **when** the judge goes on, **then** it runs every break and the hunt.
- **Given** only `needs-human` Checks are open, **when** the judge goes on, **then** it runs every break and the hunt.

## Rules
- On a green round, no fewer breaks or tries than today.
- Green is defined in one place.

## Examples
| Input | Expected output |
|-------|-----------------|
| Task verification, `test_history_steps` new red | no break, no try; both lines `skipped: a Check failed`; Result `problem` |
| Final verification, 7 old `needed: no` reds, rest green | breaks and hunt run; Result `pass with old problems` |
| All green | breaks and hunt run, after the layer ends |

## Not shown in the demo
n/a
