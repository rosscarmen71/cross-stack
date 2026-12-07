# Spec: Which requests reach a standards report

## Behaviors
- **Given** a request with none of the new "standard" phrases, **when** Output Types are inferred, **then** the existing rules, as plan 18 leaves them, pick the types.
- **Given** "what's standard for…" or "standard practice" with no request to compare, **when** Output Types are inferred, **then** `standards` is chosen and the part is not marked `compare`, even when the context holds a plan.
- **Given** "compare this with standard practice" and a plan in `Request:` or `Context:`, **when** the brief is built, **then** the `standards` part is marked `compare`.
- **Given** a request to compare from the user with no plan in it, **when** the gates are checked, **then** the user is asked for the plan before the Research Agent starts.
- **Given** a request to compare from another skill with no plan in it, **when** the brief is built, **then** nothing is asked, the part is not marked `compare`, and the missing plan is stated as an assumption.

## Rules
- The `compare` mark sits in brief item 3, next to the part's Research Scope. The brief keeps exactly five items.
- Output Types given in `Outputs:` are always kept.
- A request that names both "standard practice" and "best practice" gets both types.
- The existing `standards` triggers ("not sold on this", "is this how it's done", "would I need …") still work.

## Examples
| Input | Expected output |
|-------|-----------------|
| "What's standard for plugin systems?" | `standards`, no comparison |
| "Compare this with standard practice", with the plan in `Context:` | `standards`, marked `compare` |
| "Compare my retry design with best practice" | `best-practices`, by plan 18's rules |
| `Caller: grill-how`, "what's standard for retries?", with a plan goal in `Context:` | `standards`, no comparison |

## Not shown in the demo
- The report itself. See the global demos.
