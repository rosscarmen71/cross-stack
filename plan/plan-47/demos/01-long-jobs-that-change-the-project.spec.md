# Spec: Long jobs that change the project

The behaviors of `01-long-jobs-that-change-the-project.html`, one per path, copied word for word from its tree. Every behavior, rule and example is a requirement.

## Behaviors

- **Given** the user typed /cross-mode with a long job, **when** they ask it to work alone until it is done, such as "make every test pass, going to bed, don't stop", **then** it writes the Exit Condition down before its first change, follows playbooks/autonomous-run.md, keeps going without asking about reversible choices, puts side fixes in their own Job PRs, and opens one Job PR once the Exit Condition holds.
- **Given** the user typed /cross-mode with a long job, **when** they ask to improve one number against a target, such as "make listing 5,000 habits at least 50% faster", **then** it follows playbooks/hillclimb.md, freezes one measurement and a regression gate, tries one change at a time, keeps or reverts each with a row in decision.tsv, and opens one Job PR with the number before and after and one commit per kept change.
- **Given** the user typed /cross-mode with a long job, **when** they ask to make something look exactly like a picture or another version, **then** it follows playbooks/visual-parity.md, records the baseline screenshots before any change, never edits them, and opens a Job PR per component or safe batch once its image diff is zero.
- **Given** the user typed /cross-mode with a long job, **when** they ask to write or change a skill, **then** it follows playbooks/authoring-a-skill.md with skill-creator and this stack's rules for skills, tries the skill for real through playbooks/eval.md, and opens one Job PR.
- **Given** the user typed /cross-mode with a long job, **when** they hand it a whole project, such as "move every screen to the new router", **then** it follows playbooks/orchestrate.md as coordinator, says how many helpers and why, takes one piece through to a checked Job PR before fanning out, gives each piece one PR Owner and a checker on another model, and leaves every Job PR for the user to merge.
- **Given** the user typed /cross-mode with a long job, **when** they hand it a list of jobs, **then** it follows playbooks/autopilot-stack.md, gives each item one PR Owner off main, stacks an item only on the item it builds on, checks each at its finished head, and hands every Job PR to the user unmerged.
- **Given** the user typed /cross-mode with a long job, **when** they ask it to look after a PR that belongs to a /cross-execute run, **then** it opens /cross-execute with one line, because that run already looks after its own PRs.
- **Given** the user typed /cross-mode with a long job, **when** they ask it to look after a Job PR or a PR they opened themselves, **then** it follows playbooks/babysit.md, declares the mode, works conflicts, then review comments, then failing checks, and stops when tools/pr-watch --pr says ready, telling the user it is theirs to merge.
- **Given** the user typed /cross-mode with a long job, **when** they ask it to look after a PR someone else opened, **then** it asks once before the first push to that person's branch, follows playbooks/babysit.md on a yes, and on a no only reports what it found.

## Rules

1. **Rows.** `skills/cross-mode/SKILL.md`'s `## Where Each Request Goes` gains these rows, worded for the user: working alone until done → `playbooks/autonomous-run.md`; improving one number against a target → `playbooks/hillclimb.md`; making something look exactly like a picture or another version → `playbooks/visual-parity.md`; writing or changing a skill → `playbooks/authoring-a-skill.md`; a whole project handed over → `playbooks/orchestrate.md`; a list of jobs → `playbooks/autopilot-stack.md`; looking after a PR → `playbooks/babysit.md`, a plan's PR → opens `/cross-execute`.
2. **Which of the big ones.** As poteto-mode says: one task driven to a check is Autonomous run; one ambitious run that needs its own steps is `figure-it-out`; a standing project with many PRs and few turns from the user is Orchestrate; a queue of separate jobs is Autopilot. Work one agent could finish in the chat is not a program.
3. **Only the user merges,** in every path. The last message says which PRs wait for them. No playbook runs `gh pr merge` by itself, arms auto-merge, or pushes to main (the user's own "merge it" is `job-pr`'s, as plan 43 says), and `guard-main.py` refuses them from `cross-mode-chef` whatever its brief.
4. **The Exit Condition is written before the first change** and checked as written at the end. A plateau is not a stop. A real dead end is told to the user right away, as ticket 49 says, while the rest goes on.
5. **Side fixes get their own Job PR,** as plan 46's Found-On-The-Way Bug does, and never a ticket.
6. **More than two helpers are announced** with how many and why, before they start.
7. **Existing tests stay unchanged by the maker.** A job that needs one changed goes through `playbooks/broken-test.md` steps 3 and 4. Hillclimb's regression gate and Visual Parity's baseline are never changed by the job.
8. **Every Job PR is checked** by a fresh `cross-judge-chef` on a different model from whoever made it, and the verdict names the head commit it covers.
9. **The chat stays open.** A job that will run while the user is away says once, when it starts, that the chat and the computer must stay open, and that "carry on" picks it up if they close.

## Examples

| Input | Expected output |
|---|---|
| "make every test pass, going to bed, don't stop" | "Exit Condition: `npm test` exits 0 with 0 skipped. I'll keep going; keep this chat and your computer open." … one Job PR |
| "make `habit-cli list` with 5,000 habits at least 50% faster" | a Job PR whose Tests part shows the median before and after, and the path of `decision.tsv` |
| "look after #12" (a Task PR of plan 31) | "Opening /cross-execute on plan 31: it looks after its own PRs." |
| "look after #14" (opened by `@someone-else`) | "PR 14 is `@someone-else`'s. Push fixes to their branch? (yes/no)" |
| "do these three jobs: … " | "Starting 3 PR Owners and 3 checkers, one per job, because the jobs don't touch the same files." |

## Not shown in the demo

- How long each job takes.
- The wording of each last message; that is `03-what-you-get-back.spec.md`.
