# Spec: The Plan PR, what happens to it

The spec behind `03-the-plan-pr.html`. The full rules are in `01-a-run-with-merges.spec.md`; the rule numbers below point there.

## Behaviors
- **Given** an open Plan PR, **when** anyone merges it on GitHub and no plan waits for it, **then** the build notices within about a minute, the plan is done in main with no question in the chat, every run branch except the Pictures Branch is deleted, and the user is told their folder is behind main on GitHub and was not changed.
- **Given** an open Plan PR that a queued plan waits for, **when** it is merged in Hands-on, or in Hands-off for a plan the user did not ask to run in this chat, **then** after the same clean-up the chat asks "Plan 9 can start now: why. Start it?".
- **Given** a run in Hands-off and a plan the user asked to run in this chat that is queued waiting for this one, **when** the Plan PR is merged, **then** after the same clean-up that plan starts by itself from the latest main.
- **Given** an open Plan PR, **when** the user says "merge it" in the chat and its last commit has not changed since, **then** the chat merges it with a merge commit, and everything after a merge follows.
- **Given** a yes said before the Plan PR was open, or a Plan PR that changed after the user said "merge it", **when** the chat would merge it, **then** it merges nothing, says what changed or that an early yes does not count, and asks again.
- **Given** an open Plan PR, **when** the user asks for a change, **then** the change gets a small PR of its own into the Plan Branch, merged by the user in Hands-on and for them in Hands-off, and the Plan PR is checked again and lists it under Changed since you approved.
- **Given** an open Plan PR, **when** main moves on GitHub and taking it in needs no choice from the user, **then** the Plan PR is a draft saying Being updated while the Plan Branch takes in main, records are renumbered if needed and every Check runs again, and then it is ready and lists what came in.
- **Given** an open Plan PR, **when** main moves and taking it in leads to a clash only the user can settle, **then** the user is asked about that clash only, and the Plan PR stays a draft until it is settled.
- **Given** a Plan PR the user closed without merging, **when** they answer "change something" and say what, **then** the change gets a small PR of its own and the Plan PR is reopened.
- **Given** a Plan PR the user closed without merging, **when** they answer "keep it for later", **then** the plan is paused and every branch and worktree of the run is kept.
- **Given** a Plan PR the user closed without merging, **when** they answer "drop the plan", **then** the plan is discarded, every plan that needed it is asked about as plan 31 says, and the run's branches are deleted except the Pictures Branch.
- **Given** a Plan PR the user closed without merging, **when** they have not answered yet, **then** nothing is deleted and they are asked again at the next /cross-execute.

## Rules
- Rules 3 to 6: only the user brings the plan into main, and merging the Plan PR is the approval. No agent of the run can merge it or push to main.
- Rule 13: what is cleaned up after the Plan PR is merged.
- Rule 15: starting a waiting plan. "Asked for in this chat" means the user ran `/cross-execute` for that plan in the same chat and it was set to `queued`.
- Rule 20: main moving while the Plan PR waits.
- Rule 26: a change to the Plan PR.
- Rules 29 and 30: the Plan PR closed without merging.

## Examples
| Path | Practice run that walks it |
|------|----------------------------|
| merged on GitHub · no plan waits | Run 4: plan F, merged while the chat was closed, noticed at the next `/cross-execute` |
| merged on GitHub · ask you | Run 1: plan A, with plan B queued in another chat |
| merged on GitHub · Hands-off, asked for in this chat | Run 2: plan C, with plan D queued in the same chat |
| "merge it" · open and unchanged | Run 3: plan E |
| "merge it" · not open, or changed since | Run 1: "merge it when it's ready" said before plan A's Plan PR existed |
| ask for a change | Run 2: a comment on plan C's Plan PR |
| main moves · no clash | Run 3: a commit to a file plan E does not touch is pushed to main |
| main moves · a clash | Run 3: a commit that changes the same line plan E changed, in a different way |
| close · change something | Run 4: plan F, in the new chat |
| close · keep it for later | Run 4: plan H, the first time |
| close · drop the plan | Run 4: plan H, the second time, with plan J needing it |
| close · no answer yet | Run 4: plan F, the chat closed before answering |

## Not shown in the demo
- The catch-up in a new chat (rule 9) is the same tree, walked later.
- The renumber check is plan 36's rule 18. This plan only runs it whenever the Plan Branch takes in main.
