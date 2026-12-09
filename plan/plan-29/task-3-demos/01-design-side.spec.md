# Spec: /cross-design's side

## Behaviors
- **Given** a critique ticket, **when** the user opens `/cross-design` with it, **then** it starts from it and reads only the code it names.
- **Given** an open critique ticket on the same code, **then** the first reply links to it.
- **Given** a closed ticket on unchanged code, **then** it says the user closed it and when, and asks whether to go on.
- **Given** agreement in a session started from a ticket, **then** exactly one comment is added to it.

## Rules
- Nothing else in the project changes. Without GitHub, the only write is that comment in `critique/`.

## Examples
| Input | Expected output |
|-------|-----------------|
| Live run 6, bring the "units in 3 files" ticket | Starts from it; one comment after the yes |
| Live run 7, ask after closing it | Points to the closed ticket and asks before going on |

## Not shown in the demo
- The rest of the session, which plan 25 owns.
