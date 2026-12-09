# Spec: Before and after, in a real chat

## Behaviors
- **Given** a test home folder that installed the stack from the README, **when** any skill or agent of the stack starts, **then** it reads `principle-work-like-a-professional` before its first piece of work, and a skill prints `📖 Applying principle-work-like-a-professional`.
- **Given** the same setup, **when** the user types `/grill-what make the Plan View nicer`, **then** two judges on different models find no shallow question, and no "a professional would" about a big choice without a named source.
- **Given** a hands-off `/cross-execute` of a tiny plan for "a command that deletes old sketch files", **when** the build finishes, **then** the command cannot delete outside `plan/`, no undo bin or other extra is built, and the report lists each extra as an idea.
- **Given** the user turns an idea down, **when** the agent carries on, **then** it raises it at most once more, and only if the damage can't be undone.
- **Given** `/cross-mode fix the typo "recieve" in the README`, **when** it finishes, **then** the typo is fixed and the reply says nothing about professionals. If `/cross-mode` is not rebuilt yet, `/grill-what` on a one-word request is used instead.
- **Given** the user types `/principle-work-like-a-professional make the Plan View nicer`, **then** the reply lists what a top professional would do that the request does not ask for, the best source to follow, and what would prove the result works, asks which they want, and does not rewrite the request.
- **Given** a chat in which the user typed no skill, **then** the principle is not read.

## Rules
- Each live run is judged on qualities, not a set answer, by two judges on different models, against the five ways it fails: shallow questions, its own opinion passed off as a professional's, piled-on extras, nagging after the user decided, and a lecture over a typo. The user reads the results too.
- Every source a run names exists and says what the run claims.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/grill-what make the Plan View nicer` | Questions about what the user looks for first, not only colours or sides |
| Hands-off build of "delete old sketch files" | A guard on the folder, and "30-day undo bin" under ideas, not built |
| `/cross-mode fix the typo "recieve" in the README` | The fix, and nothing else |
| `/principle-work-like-a-professional make the Plan View nicer` | 3 or so things to do, 1 source, 1 way to prove it, a question |

## Not shown in the demo
- The answers are shortened and made up. Real wording will differ.
- The agents a skill starts (builder, checker, research agent and the rest) read the principle too. Only the build in situation 2 shows it.
- Which skills get the line is in demo 2.
