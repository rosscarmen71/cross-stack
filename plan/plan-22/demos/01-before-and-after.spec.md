# Spec: Before and after, in a real chat

## Behaviors
- **Given** a test home folder that installed the stack from the README and has no pstack plugin, **when** the user types `/how how does /cross-map pick the next ticket?` in a copy of this project, **then** the answer walks the steps in order, and every `file:line` it names exists and says what the answer claims.
- **Given** the same setup, **when** the user types `/why why did the verification hook start blocking edits?`, **then** the answer names commits `e66bbbb` and `bfce77c`, marks each claim as found or guessed, and lists every source it could not reach.
- **Given** the same setup, **when** the user types `/correct`, **then** it names a mistake that happened at least twice with its commits, says which level it chose and why a higher one did not work, adds a guard that fails on the code from before one of those commits, and leaves one commit for each mistake on the current branch.
- **Given** `/correct` has finished, **when** the user runs `git status` and `git log origin/<branch>..`, **then** nothing has been pushed, no PR exists, and the only new commits are the guards.
- **Given** a chat in which the user typed no skill, **when** they ask for a one-line change, **then** no principle is read and no pstack skill starts.
- **Given** a project with no Slack, Sentry or other services connected, **when** `/why` runs, **then** it uses git and GitHub and lists the others as not checked.
- **Given** `/recall` with no project named, **when** it reads past chats, **then** it opens only the current project's folder under `~/.claude/projects/`.

## Rules
- No citation is invented: every commit, PR, file and line in a stored answer exists and supports the claim.
- No pstack skill pushes, opens a PR or merges.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/how how does /cross-map pick the next ticket?` | Steps with references such as `skills/cross-map/SKILL.md:129` and `trackers/github.md:43` |
| `/why why did the verification hook start blocking edits?` | `e66bbbb`, `bfce77c`, decision record 0005, and "Slack, Sentry: not checked" |
| `/correct` | The repeated mistake "the hook refused allowed writes" (`e66bbbb`, `bfce77c`), a guard, and 1 local commit |
| "fix the typo in the README" (no skill) | The typo is fixed, and no principle or skill is read |

## Not shown in the demo
- The answers in the demo are shortened. Real ones are longer.
- Whether the user's own computer shows two copies of a skill (for example `why` and `pstack:why`) while the pstack plugin is installed. That is expected and not a failure.
- The commit hash `a1b2c3d` and the exact guard are made up.
- `/recall`, `/reflect`, `swarm` and the other skills are not shown here. Demo 2 lists who can start each one.
