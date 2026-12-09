# Spec: A camp with its drawing

## Behaviors
- **Given** a camp explained in full, **when** the Research Agent writes it, **then** its first part is a `Drawing` block: a fenced block opened with ` ```drawing <kind> `, where the kind is `steps`, `tree`, `before-after` or `screen`.
- **Given** several camps in one disagreement, **then** every one of their drawing blocks uses the same kind.
- **Given** nearly everyone agrees, **then** the one way gets a drawing block. **Given** a `research-options` report, **then** each way gets one. **Given** a brainstorm, **then** each direction gets one.
- **Given** a one-line disagreement, a one-fact answer, or a "hardly anyone wrote about it" report, **then** there is no drawing block.

## Rules
- `steps`: one line of items joined by `->`.
- `tree`: one item per line, with two spaces of indent per level.
- `before-after`: exactly two lines, starting `before:` and `after:`.
- `screen`: one line per row, and each box written as `[ text ]`.
- The drawing shows only what that camp's "how it works" says.
- Nothing else in plan 27's layout files or method changes (must-have 7).

## Examples
| Input | Expected output |
|-------|-----------------|
| Passkeys camp | ` ```drawing steps ` `Tap "Sign in" -> Fingerprint -> Signed in` |
| Folder-layout camps | Both camps use `tree` |
| One-line "stay signed in" disagreement | No drawing block |

## Not shown in the demo
- How the page draws each kind (Task 30.2).
