# Spec: Who may start whom? (the hook on the Agent tool)

## Behaviors
- **Given** a cross-execute-sub-chef, **when** it starts a cross-helper-chef, cross-runner-chef, cross-judge-chef, cross-verification-chef or cross-execute-sub-chef, **then** the call is allowed.
- **Given** a cross-execute-sub-chef that needs a fact from outside the repo, **when** it starts a cross-research-chef, **then** the call is refused with "Refused by the cross-execute guard (ADR 0018): a cross-execute-sub-chef starts only cross-helper-chef, cross-runner-chef, cross-judge-chef, cross-verification-chef, cross-execute-sub-chef, never cross-research-chef. Return blocked with your question. The Execution Agent gets the research done."
- **Given** a cross-execute-sub-chef, **when** it starts any other type, for example general-purpose, fork or a call with no type, **then** the call is refused with "Refused by the cross-execute guard (ADR 0018): a cross-execute-sub-chef starts only cross-helper-chef, cross-runner-chef, cross-judge-chef, cross-verification-chef, cross-execute-sub-chef, never general-purpose. Do this piece yourself."
- **Given** a cross-runner-chef or cross-helper-chef, at any Nesting Depth, **when** it starts a cross-helper-chef, **then** the call is allowed, and the new Helper carries the same hook.
- **Given** a cross-helper-chef (a cross-runner-chef gets the same text with its own name), **when** it starts a cross-judge-chef or a cross-verification-chef, **then** the call is refused, for a judge with "Refused by the cross-execute guard (ADR 0018): a cross-helper-chef starts only cross-helper-chef, never cross-judge-chef. Put what you need in your Return."
- **Given** a cross-helper-chef (a cross-runner-chef gets the same text with its own name), **when** it starts any other type, **then** the call is refused, for general-purpose with "Refused by the cross-execute guard (ADR 0018): a cross-helper-chef starts only cross-helper-chef, never general-purpose. Do this piece yourself."
- **Given** a cross-judge-chef or cross-check-helper-chef, **when** it starts a cross-check-helper-chef, **then** the call is allowed, and the new Helper has no edit tools.
- **Given** a cross-judge-chef (a cross-check-helper-chef gets the same text with its own name), **when** it starts any other type, **then** the call is refused, for general-purpose with "Refused by the cross-execute guard (ADR 0018): a cross-judge-chef starts only cross-check-helper-chef, never general-purpose. Do this piece yourself."
- **Given** a cross-verification-chef, **when** it starts a cross-verification-helper-chef, or the cross-judge-chef that /cross-verification asks for, **then** the call is allowed.
- **Given** a cross-verification-chef, **when** it starts any other type, **then** the call is refused, for cross-helper-chef with "Refused by the cross-execute guard (ADR 0018): a cross-verification-chef starts only cross-verification-helper-chef, cross-judge-chef, never cross-helper-chef. Do this piece yourself."
- **Given** a cross-verification-helper-chef, **when** it starts a cross-verification-helper-chef, **then** the call is allowed.
- **Given** a cross-verification-helper-chef, **when** it starts any other type, **then** the call is refused, for a judge with "Refused by the cross-execute guard (ADR 0018): a cross-verification-helper-chef starts only cross-verification-helper-chef, never cross-judge-chef. Put what you need in your Return."

## Rules
- The hook decides by the type of the agent that makes the call and the call's `subagent_type`. A call with no `subagent_type` counts as `general-purpose`.
- A refused call exits with code 2 and the text on stderr. The refused type in the text is the one that was asked for.
- The text ends "Put what you need in your Return." when the refused type is `cross-judge-chef` or `cross-verification-chef`, "Return blocked with your question. The Execution Agent gets the research done." when it is `cross-research-chef`, and "Do this piece yourself." for every other type.
- The same answer is given at every Nesting Depth, because every type carries its own hook.

## Examples
| Input | Expected output |
|-------|-----------------|
| `cross-helper-chef` starts `cross-helper-chef` | exit 0 |
| `cross-helper-chef` starts `cross-verification-chef` | exit 2, "... never cross-verification-chef. Put what you need in your Return." |
| `cross-runner-chef` starts `cross-judge-chef` | exit 2, "a cross-runner-chef starts only cross-helper-chef, never cross-judge-chef. ..." |
| `cross-execute-sub-chef` starts `cross-judge-chef` | exit 0 |
| `cross-judge-chef` starts `cross-check-helper-chef` | exit 0 |
| `cross-check-helper-chef` calls Agent with no `subagent_type` | exit 2, "... never general-purpose. Do this piece yourself." |

## Not shown in the demo
- The depth limit. Claude Code itself withholds the Agent tool at the limit; the hook input has no depth field.
- The ceilings on agents alive and on children. They are slot budgets in the Brief, not a hook rule.
- The `cross-execute-chef` and `cross-research-chef`: this hook does not limit what they start.
- The sub-chef branch works for real only once Task 15.3 adds `Agent` to the matcher in the sub-chef's definition. Until then it can be shown only by giving the hook a sample call.
- The refusal texts come from a throwaway prototype of the hook that was given sample calls, not from a real run.
