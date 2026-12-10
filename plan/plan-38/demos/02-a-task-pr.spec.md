# Spec: A Task PR, what happens to it

The spec behind `02-a-task-pr.html`. The full rules are in `01-a-run-with-merges.spec.md`; the rule numbers below point there.

## Behaviors
- **Given** a run in Hands-off, **when** a Task passes its verification and the PR Review and nobody comments on its PR, **then** its Task PR is opened and merged for the user right away, stays on GitHub to look back at, and its branch is deleted.
- **Given** a Task PR that was merged for the user in Hands-off, **when** the user comments on it asking for a change, **then** a fix PR is opened, reviewed and merged for them, and the reply below the comment links it and shows before and after.
- **Given** a Task PR waiting for the user in Hands-on, **when** the user has not acted on it yet, **then** building goes on, and every Task that needs it is built on its branch, with a PR that starts with "Merge 7.2 first".
- **Given** a Task PR waiting in Hands-on, **when** anyone merges it on GitHub with any button, **then** the build notices within about a minute without being told, the Plan Branch takes it in, its branch is deleted, and each PR built on it is moved onto the Plan Branch and catches up once.
- **Given** a Task PR waiting in Hands-on, **when** the user says "merge it" in the chat, **then** the build merges it for them without asking again, after checking the Task again only if the Plan Branch moved since its verification.
- **Given** a Task PR waiting in Hands-on, **when** the user leaves a clear comment or submits a review asking for a change that breaks nothing, **then** the fix goes into the same PR, every PR on top becomes a draft until this one is merged, and the build replies below the comment with before and after.
- **Given** a Task PR waiting in Hands-on, **when** the user leaves a comment whose meaning is unclear, **then** the build replies with what it would do and asks what they mean, and changes nothing for that comment until they answer.
- **Given** a Task PR waiting in Hands-on, **when** the user asks for a change that would break something, **then** the build replies with what would break and why, and the user decides.
- **Given** a Task PR the user closed without merging, **when** they answer "drop it", **then** the Task is dropped, every Task that needs it is asked about the same way, and its branch is deleted.
- **Given** a Task PR the user closed without merging, **when** they answer "build it differently" and say how, **then** the Task is rebuilt from their words as a new Task PR, and the old branch is deleted once the new PR is merged.
- **Given** a Task PR the user closed without merging, **when** they have not answered yet, **then** nothing is deleted, everything that does not need that Task keeps building, and they are asked again at the next /cross-execute.

## Rules
- Rule 1: `Mode` decides who merges a Task PR. `Hands-off` merges it right after the PR Review says `ok`.
- Rules 8 to 11: "noticed within about a minute" means the PR Watcher's 60-second check, or the catch-up at the next `/cross-execute`.
- Rule 12: a Task PR merged with any of GitHub's three buttons is handled the same way.
- Rule 14 and `../task-2-demos/01-can-this-branch-go.html`: when a branch is deleted.
- Rules 16 to 19: building on a waiting PR, `in review`, and catching up once.
- Rules 22 to 25: what starts work on a change, drafts on top, and replies.
- Rules 28 and 30: a Task PR closed without merging.
- Every path above is walked at least once in the practice runs, as the table below says.

## Examples
| Path | Practice run that walks it |
|------|----------------------------|
| Hands-off · no comment | Run 2: both Tasks of plan C |
| Hands-off · comment later | Run 2: a comment on C.1's merged PR |
| Hands-on · nothing yet | Run 1: A.3 is built on A.2 while A.2's PR waits |
| Hands-on · merge on GitHub | Run 1: A.1, merged with "Rebase and merge"; A.2, merged with "Squash and merge" |
| Hands-on · "merge it" | Run 1: A.3 |
| Hands-on · comment, clear and safe | Run 1: "make the color darker" on A.2 |
| Hands-on · comment, unclear | Run 3: "do it like the other one" on E.1 |
| Hands-on · comment, would break something | Run 3: "drop the save button" on E.1, which E.2 needs |
| Hands-on · close, no answer yet | Run 3: E.2 closed, the chat closed before answering, then asked again in a new chat |
| Hands-on · close, build it differently | Run 3: E.2, answered in the new chat |
| Hands-on · close, drop it | Run 3: E.3 |

## Not shown in the demo
- What a PR looks like is plan 36's. This tree only says what happens to it.
- A Task that needs two waiting Tasks (rule 17), commits someone else pushed (rule 27) and switching modes in the middle (rule 2) are in the rules, not in the tree.
