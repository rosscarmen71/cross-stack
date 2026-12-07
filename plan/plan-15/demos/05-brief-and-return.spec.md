# Spec: A brief and a return, filled in

## Behaviors
- **Given** a sub-chef splits a Task across helpers, **when** it starts helper B, **then** helper B's brief has five labelled parts: goal (one sentence), files (may edit / read only, naming which other helper owns a read-only file being written), rules it inherits (each with its source), what to return, and what is already ruled out.
- **Given** a helper at depth 3 of 4, **when** its brief lists its rules, **then** it says it may start up to 5 helpers and that those can start none.
- **Given** a helper finishes, **when** it returns, **then** the return has: result (done / partly done / blocked), files changed as a list, findings each with `file:line`, and what it did not do with the reason.
- **Given** a helper reports work it did not do because the file is outside its file list, **when** the parent's file scope does not include that file either, **then** the parent lists it under "what I didn't do" in its own return, so the gap reaches the top.
- **Given** a return lists files changed, **when** the parent reads it, **then** the parent can check that no two helpers changed the same file.

## Rules
- A brief never omits any of the five parts; "none" is written where a part is empty.
- Every inherited rule in a brief names where it came from.
- A return never paraphrases a finding without its `file:line` or source.
- Nothing a helper did not do is dropped: it appears in its return and, if unhandled, in every parent's return up to the top.

## Examples
| Input | Expected output |
|-------|-----------------|
| Vague brief "Do the UI part of the CSV export Task" | Not allowed: missing files, rules, return shape, ruled-out list |
| Helper B cannot add an error toast (`src/ui/toast.ts` not in its list) | Return: result "partly done", toast under "what I didn't do" |
| `toast.ts` not in the Task's scope either | The sub-chef's own return lists it under "what I didn't do" |

## Not shown in the demo
- The sample project, its files and the CSV feature are made up; only the shape of the brief and return is the demo.
- The exact formatting (headings, order on screen) of a real brief or return.
