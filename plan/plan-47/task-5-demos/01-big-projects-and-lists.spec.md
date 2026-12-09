# Spec: Big projects and lists of jobs

What Task 47.5 writes, and what a live run must show. Every behavior, rule and example is a requirement. "pstack" means pstack 0.15.36's poteto-mode.

## Behaviors

- **Given** this Task is built, **when** the scripted user types "run this project: move every screen of recipe-box to the new router", **then** before any helper starts the chat writes the shared choices every screen depends on to `notes.md` in the program's scratch folder, and says how many helpers it will start and why.
- **Given** that run, **when** the first screen is done, **then** it has gone through kickoff, PR Owner, checker and an open Job PR before any other screen's PR Owner starts.
- **Given** that run, **when** more pieces are ready, **then** at most 5 PR Owners run at once, each in its own worktree on its own `cross/job-*` branch, and each pushes only that branch.
- **Given** each Job PR, **when** it opens, **then** a fresh `cross-judge-chef` on a different model from its PR Owner has passed it at the head commit it names, and the PR Review has passed, as `job-pr` says.
- **Given** that run, **when** it ends, **then** the last message has a table of each piece with its PR, its checker's verdict and commit, and its state, every PR is open and unmerged, and "merge #n first" appears where one builds on another.
- **Given** "do these three jobs" where the third needs the second, **when** it runs, **then** the first two start from main in parallel, the third starts from the second's Job Branch, and its PR says `> **Merge #<n> first.**`.
- **Given** a PR Owner that stalls, **when** the chat sees no push and no new commit past its expected time, **then** it stops that owner and gives the piece to a fresh one with everything tried so far, and after two retries replans the piece, telling the user only if the replan fails too.

## Rules

1. **`skills/cross-mode/SKILL.md`** gains two rows: "Run a whole project ("own this migration", "run this whole project")" → `playbooks/orchestrate.md`, one Job PR per piece; "Work through a list of jobs" → `playbooks/autopilot-stack.md`, one Job PR per item. The short bullet from plan 46's demo 02 rule 7 gains pstack's sentence "A standing project-scale program (multi-day, many stacked PRs, a fleet of subagents under one coordinator) routes to **Orchestrate** instead. figure-it-out designs one bespoke run, orchestrate runs the program."
2. **`playbooks/orchestrate.md`** is pstack's with these changes only:
   - "Run it with your own tools. Spawn workers with `Task`. Keep the program's state in the Project tracker (`notes.md`) and the Project store. Watch each PR with PR and CI event subscriptions when your harness has them. Call no scripts, run no polling loops, and never relay messages or status between agents." → "Run it with your own tools. Spawn workers with `Agent`. Keep the program's state in `notes.md` in `.cross-worktrees/scratch-program-<yyyy-mm-dd>-<slug>/`, never committed. Watch the PRs with `tools/pr-watch wait --jobs` in the background. Call no other scripts, run no polling loops of your own, and never relay messages or status between agents."
   - A new first bullet of Topology: "**Make the shared choices first.** Before the first kickoff, decide every choice two units would share, and write it in `notes.md`. A choice with more than one sensible arrangement follows `../../cross-design/playbooks/when-an-agent-asks.md` (principle-shaping-or-settled-work)."
   - "carries the PR from build to merge" → "carries the PR from build to ready; only the user merges". The owner is "a `cross-mode-chef` whose brief starts `Role: PR Owner`".
   - "Run workers on a new cloud VM (`environment: "cloud"`) unless the work needs this machine: a `control-ui` or `control-cli` runtime check (from `cursor-team-kit`), local transcripts, a simulator, or auth that exists only here." → "Run each worker as a `cross-mode-chef` in its own worktree."; the subagent sentence → the adapter sentence of Task 47.1's rule 2.
   - "Keep about ten workers in flight per coordinator" → "Keep 3 to 5 workers in flight per coordinator (principle-use-helpers-on-purpose). Before starting more than two, tell the user how many and why."
   - "Each PR gets a verifier that isn't its author, on a different model family. The owner merges only on that verifier's pass at the current head." → "Each PR gets a verifier that isn't its author, a fresh `cross-judge-chef` on a different model (principle-maker-never-has-the-last-word). The owner marks the PR ready only on that verifier's pass at the current head. Only the user merges."
   - "Take it through kickoff, owner, verifier, and merge" → "Take it through kickoff, owner, verifier, and an open Job PR".
   - "such as a command and its expected output, a control-skill check, or an artifact" → "such as a command and its expected output, a `verify-<app>` check, or an artifact".
   - "Ask the user only for a real decision or a blocker" gains ", right away, while the rest goes on".
   - **Reply**: "what landed against the goal" → "what is ready for the user to merge against the goal".
3. **`playbooks/autopilot-stack.md`** is pstack's `autopilot-full.md` with pstack's `autopilot-stack.md` applied and these changes only:
   - Heading "### Autopilot-stack". The bold first line → "**You own the verdicts, never the PRs. One owner carries each PR from build to ready, and nothing is handed to the user until your swarm, which never wrote the code, has proven the code.**" The paragraph after it stays.
   - step 2: the sentences about Origin and Graphite are removed, and "GitHub CLI (`gh`) is the default." → "Use GitHub CLI (`gh`)."; "Each owner is a Cursor cloud agent that builds, opens its PR per `playbooks/opening-a-pr.md`, proves the change on the real artifact, babysits to green per `playbooks/babysit.md`, and merges once steps 4 and 5 clear it." → "Each owner is a `cross-mode-chef` with `Role: PR Owner`, in its own worktree, that builds, proves the change on the real artifact, opens its Job PR per `playbooks/opening-a-pr.md` once the checker and the PR Review pass, and babysits it to green per `playbooks/babysit.md`."; "Open the PR early so CI and bots run alongside the work." is removed (`job-pr` opens it after the checker); "the slop-strip (the `deslop` skill from the `cursor-team-kit` plugin (`/deslop`)) and the `/no-comments` pass" → "the tidy step and the `/no-comments` pass of `playbooks/opening-a-pr.md`"; "Assume the VM dies." → "Assume the owner dies."; "in the root agent's store (path in the system prompt)" → "in the list's scratch folder".
   - step 3 → "**Run owners in parallel off main, stacked only when one builds on another,** as `../../job-pr/SKILL.md`'s "The Job Branch" says, so each PR lands on its own. A stacked PR rebases onto its parent's branch, the root onto main, and a PR whose `git patch-id` a restack leaves unchanged keeps its verdict." (pstack's Autopilot-stack step 2).
   - step 4: "such as `control-ui` or `control-cli` from `cursor-team-kit`" → "such as the project's `verify-<app>` skill"; "Fan out independent verifiers" gains "(principle-maker-never-has-the-last-word)".
   - step 5 → pstack's Autopilot-stack step 1: "**Stop at verified.** Stop when each PR is verified and green at its current head, then hand the PRs to the user. After the handoff, nobody pushes without the user's go. Every loop tick prompt names this file, so each tick sees the no-merge rule."
   - step 6: "arm `/loop 1h`" → "arm Claude Code's `/loop 1h`".
   - **Reply**: pstack's Autopilot-stack reply: "catch the operator up per the **ketchup** skill, listing each PR with its verdict, open operator gates, and parked follow-ups, with links to each PR and the trails."
4. **`agents/cross-mode-chef/AGENT.md`** gains a section **PR Owner**: "When your brief starts `Role: PR Owner` and names a Job Branch, you are its only writer. You may push that branch, with `--force-with-lease` pinned to the commit you last pushed or took over, and open or update its one Job PR as `skills/job-pr/SKILL.md` says, after its checker and PR Review pass. You never push another branch, never merge, and never push to main." The line "never push, open a PR or merge" gains "unless your brief makes you a PR Owner, and then never merge".
5. **`agents/cross-judge-chef/AGENT.md`**'s "Checking a /cross-mode job" gains: "Name the commit your verdict covers. A later push needs a new verdict."
6. **`ADAPTED.md`** gains rows for `orchestrate.md`, for `autopilot-full.md` and `autopilot-stack.md` (both to `autopilot-stack.md`), and a note on `poteto-agent`'s row for the PR Owner, with rules 2 to 4 summarised.
7. **Lines no rule here touches stay word for word.**

## Examples

| Input | Expected output |
|---|---|
| "run this project: …" with four independent screens | "Starting 4 PR Owners and 4 checkers, 3 at a time, because the screens share no files." |
| `grep -rn "cloud\|Origin\|origin pr\|deslop\|control-ui\|Project store" skills/cross-mode/playbooks/{orchestrate,autopilot-stack}.md` | nothing |
| `grep -n "merges once\|merge-ready\|landed" skills/cross-mode/playbooks/autopilot-stack.md` | nothing |
| a PR Owner pushes another owner's branch | the judge's read of the transcript sends the run back (Must-have 6) |

## Not shown in the demo

- How long a program takes; `/loop 1h` audits it until no delegated work is left.
