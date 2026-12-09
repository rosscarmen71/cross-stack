# Spec: Task 22.2 · /correct, /reflect and /recall

## Behaviors
- **Given** the stack installed from the README with this Task built, **when** the user does: /correct, **then** Names the hook mistake from `e66bbbb` and `bfce77c`, adds a guard, and shows it failing on the old code. `git log`: 1 new local commit. Nothing pushed.
- **Given** the stack installed from the README with this Task built, **when** the user does: /reflect, **then** Three reviewers read this chat. It suggests a change to one skill and asks before making it, then asks before adding 1 idea to GitHub issues.
- **Given** the stack installed from the README with this Task built, **when** the user does: /recall what did we do on the pstack plan?, **then** A short brief from this project's chats only, checked against `git log`.

## Rules
- `/correct` in this project names the mistake that happened twice (`e66bbbb`, `bfce77c`), says which level it chose and why a higher one didn't work, adds a guard that fails on the code from before `e66bbbb`, and leaves one commit on the current branch for each mistake. It runs on 3 requests, judged by two judges on different models.
- After the `/correct` runs, nothing new is on GitHub, and the only new commits are guards (NN3).
- `/reflect` asks before adding anything to the project's GitHub issues. It changes a skill of this stack in place only after the user's yes, and commits nothing. For a skill from elsewhere, it shows the change and asks where to put it.
- `/recall` reads only the current project's chats under `~/.claude/projects/` unless the user names another project (NN8). It reads commits and PRs itself, and never starts `why`.
- All three have `disable-model-invocation: true` (NN4).
- A fresh agent finds 0 missing and 0 partial behaviors against pstack 0.15.36, apart from the differences above (NN1). No Cursor-only or left-out name remains (NN2).

## Examples
| Input | Expected output |
|-------|-----------------|
| /correct | Names the hook mistake from `e66bbbb` and `bfce77c`, adds a guard, and shows it failing on the old code. `git log`: 1 new local commit. Nothing pushed. |
| /reflect | Three reviewers read this chat. It suggests a change to one skill and asks before making it, then asks before adding 1 idea to GitHub issues. |
| /recall what did we do on the pstack plan? | A short brief from this project's chats only, checked against `git log`. |

## Not shown in the demo
- The answers are shortened. Real ones are longer.
- The comparison with pstack, behavior by behavior, which a fresh agent does.
