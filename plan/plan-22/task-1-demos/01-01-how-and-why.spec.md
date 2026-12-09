# Spec: Task 22.1 · /how and /why, and what every pstack skill shares

## Behaviors
- **Given** the stack installed from the README with this Task built, **when** the user does: /how how does /cross-map pick the next ticket?, **then** Steps 1–5 with references such as `skills/cross-map/SKILL.md:129` and `trackers/github.md:43`, and one thing to watch out for.
- **Given** the stack installed from the README with this Task built, **when** the user does: /why why did the verification hook start blocking edits?, **then** `486a624` adds the hook, `e66bbbb` and `bfce77c` loosen it. Each claim is marked found or guessed. Slack and Sentry: not checked.
- **Given** the stack installed from the README with this Task built, **when** the user does: (a /cross-execute bug fix reaches step 2), **then** Runs `git log` and reads the related PRs itself. No `why`.

## Rules
- `/how` "how does /cross-map pick the next ticket?" walks the steps in order, and every `file:line` it names exists and says what the answer claims. It runs on 3 requests (normal, hard, hold back), judged by two judges on different models.
- `/why` "why did the verification hook start blocking edits?" names commits `e66bbbb` and `bfce77c`, marks each claim as found or guessed, and lists every source it couldn't reach. It runs on 3 requests, judged the same way.
- `skills/why/` has all 13 of pstack's files, and `skills/how/` all 3. A fresh agent finds 0 missing and 0 partial behaviors (NN1).
- `why` has `disable-model-invocation: true` (NN4). `how` has it too, and steps that name it open its file.
- `skills/cross-execute/playbooks/bug-fix.md` step 2 reads the related commits and PRs itself, and names no `why`.
- `skills/third-party/pstack/claude-code.md` holds poteto-mode's Subagents section from 0.15.36, and no `/pstack:<name>` row.
- `skills/third-party/pstack/ADAPTED.md` has one row for every skill and agent in this plan: name, pstack path, version 0.15.36, commit `05b49176` (NN9).
- No file of this Task names a Cursor-only thing or a left-out skill (NN2), and every test that passed before still passes (NN10).

## Examples
| Input | Expected output |
|-------|-----------------|
| /how how does /cross-map pick the next ticket? | Steps 1–5 with references such as `skills/cross-map/SKILL.md:129` and `trackers/github.md:43`, and one thing to watch out for. |
| /why why did the verification hook start blocking edits? | `486a624` adds the hook, `e66bbbb` and `bfce77c` loosen it. Each claim is marked found or guessed. Slack and Sentry: not checked. |
| (a /cross-execute bug fix reaches step 2) | Runs `git log` and reads the related PRs itself. No `why`. |

## Not shown in the demo
- The answers are shortened. Real ones are longer.
- The comparison with pstack, behavior by behavior, which a fresh agent does.
