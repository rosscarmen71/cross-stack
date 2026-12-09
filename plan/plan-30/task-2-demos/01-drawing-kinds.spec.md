# Spec: From a drawing block to a picture

## Behaviors
- **Given** a `steps` block, **then** the page draws one box per item, left to right, joined by arrows. A long chain wraps onto the next line.
- **Given** a `tree` block, **then** the page draws folders or items indented by level, with branch lines.
- **Given** a `before-after` block, **then** the page draws two panels side by side, labelled Before and After.
- **Given** a `screen` block, **then** the page draws one framed screen, with one box per `[ text ]`, row by row.
- **Given** a block the script cannot read, **then** the page shows its text as it is, and loses nothing.

## Rules
- The picture holds exactly the words of the block, no more.
- Every camp in one disagreement is drawn at the same size, so the camps line up.

## Examples
| Input | Expected output |
|-------|-----------------|
| `Tap "Sign in" -> Fingerprint -> Signed in` | 3 boxes, 2 arrows |
| `steps` with no `->` | The text as it is |

## Not shown in the demo
- The rest of the page, which is global demo 01.
