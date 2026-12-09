# Spec: Looking after a PR

What Task 47.2 writes, and what a live run must show. Every behavior, rule and example is a requirement. "pstack" means pstack 0.15.36's poteto-mode.

## Behaviors

- **Given** this Task is built, **when** the scripted user types `/cross-mode look after #<n>` on a Job PR with a failing test, a review comment and a noisy bot comment, **then** the first message declares the mode (`drive`), the comment is changed in the same PR with a reply below it, the bot comment gets a reply with the concrete reason it is noise and no code change, the test is fixed in a commit whose test failed first, and the chat stops when `pr-watch` says `ready`.
- **Given** that run, **when** it stops, **then** the PR is open and unmerged, and the last message says "It is yours to merge. I did not merge it."
- **Given** a PR the scripted user opened by hand, **when** they say "check on #<m>", **then** it runs one `check` pass and reports, and pushes nothing.
- **Given** a PR opened by another account, **when** the scripted user says "look after #<k>", **then** it asks once "PR <k> is `@<author>`'s. Push fixes to their branch? (yes/no)" before any push; on "no" it reports only.
- **Given** a Task PR of a plan run, **when** the scripted user says "look after #<t>", **then** it says "Opening /cross-execute on plan <id>: it looks after its own PRs." and reads `skills/cross-execute/SKILL.md`.
- **Given** "merge it when it's green" about a Job PR, **when** the chat answers, **then** it arms nothing and does not merge later by itself; it says in one line that it stops at ready, and that the user then merges on GitHub or says "merge it", as `job-pr` allows.

## Rules

1. **`skills/cross-mode/SKILL.md`** gains one row: "Look after a PR ("babysit", "get it green", "check on #12", "answer the comments")" → `playbooks/babysit.md`; a plan's PR → opens `/cross-execute`. `## Working Rules` gains pstack's Babysit bullet back, with "the **Babysit** playbook (`playbooks/babysit.md`), not Cursor's built-in babysit skill, whose description matches the same words" → "`playbooks/babysit.md`", and its last sentence about `drive` inside a phase agent kept. pstack's Bugbot bullet comes back with "Bugbot or the agentic security review commented" → "A review bot commented", and its rubric path `references/bugbot-triage.md`.
2. **`playbooks/babysit.md`** is pstack's `babysit.md` with these changes only:
   - The bold first line's "stop where the human's call begins" stays. The sentence "This playbook replaces Cursor's built-in babysit skill … same words." is removed. "A request to land or ship is `playbooks/shipping.md`, which begins where this playbook ends." → "A request to merge, land or ship gets one line: merging is the user's, and this playbook stops at ready."
   - "Finish the stack, get it green here, then land it through Shipping." → "Finish the stack, get it green here, then hand it to the user to merge."
   - A new step 0, **Whose PR.** "A PR whose head is `cross/plan-*` belongs to a `/cross-execute` run: open `/cross-execute` with one line, and stop here. A PR whose author is not the user and that no cross skill made: ask once before the first push to its branch; on a no, use `check` and push nothing."
   - step 1: every sentence about Origin and Graphite is removed; "GitHub CLI (`gh`) is the default." → "Use GitHub CLI (`gh`)."
   - step 3: "check nothing else is already on it" → "check that nothing else is already on it: no `tools/pr-watch wait` for it running (`ps`), and no `/cross-execute` run owning it".
   - step 4: "An Autopilot-full or Autopilot-stack owner" → "An Autopilot-stack PR Owner"; "per `playbooks/autopilot-full.md` step 2" → "per `playbooks/autopilot-stack.md` step 2".
   - step 6: "status comes from `scripts/watch-pr/watch-pr`. Run it directly. It emits JSON by default and accepts `--pretty` for humans. In `check` mode pass `--status-only`. The bare command polls until a terminal verdict, which is `drive` behavior." → "status comes from `tools/pr-watch` at this stack's root. `check --pr <n>` is one pass, for `check` mode. `wait --pr <n>` polls until a verdict, which is `drive` behavior." Every sentence about Origin is removed. "`READY`", "`WAITING`", "`ADVANCE`" and "`COMPLETE`" → `ready`, `waiting`, `advance` and `complete`. "Run `drive` and `background` under `/loop` in dynamic mode." → "Run `drive` and `background` under Claude Code's `/loop` in dynamic mode, with `pr-watch wait` in the background as the watcher." The rest of step 6 stays, the frozen bottom-to-top list included, given as repeated `--pr` values.
   - step 8: "Bugbot is triaged skeptically, always." → "Review bots are triaged skeptically, always."; the Origin reply sentence is removed; "On GitHub, use the watcher's Bugbot pass count. On Origin, derive the pass count from `origin pr thread list` and the review history." → "Count the bot's passes from the PR's review history with `gh api`."; the red-first proof gains "(principle-maker-never-has-the-last-word)". A person's comment on a Job PR is handled as `../../job-pr/SKILL.md` "After It Opens" says.
   - step 9: "Babysitting never authorizes merging. Only an explicit request to merge, land, ship, or merge when ready does. Route that request to Shipping." → "Babysitting never merges, and never arms a merge for later. A request to merge when ready gets one line: this stops at ready, and then the user merges on GitHub or says 'merge it', as `../../job-pr/SKILL.md` allows." The sweep keeps "and its own PR" as "in its own Job PR". The Origin clause is removed.
   - The last line → "`drive` ends at ready. The user merges."
3. **`references/bugbot-triage.md`** is pstack's, word for word.
4. **`tools/pr-watch`** gains `--pr <number>`, which may be given more than once, bottom to top, for a stack. It works with `check` (one pass) and `wait` (polls about once a minute, as plan 38 does, until a verdict differs from the last one printed). For each PR it prints one line, `#<n> <verdict> <reason>`, with these verdicts: `ready` (checks green, GitHub says mergeable, no unresolved review thread, no change requested), `waiting` (checks running, a review requested, or a merge queue holding it, reason `merge-queue`), `blocked` (a failing check, a conflict, an unresolved thread or a change requested; the reason names which), `advance` (the lowest PR of a stack merged, so the next is now the frontier), `complete` (every PR given is merged), `merged` and `closed`. Exit 0 for `ready`, `advance`, `complete` and `merged`, 1 for `blocked` and `closed`, 3 for `waiting` when `check` is used, 2 for a usage error. It reads only; it never writes a file or changes a git ref. What it prints without `--pr` does not change.
5. **`ADAPTED.md`** gains rows for `babysit.md` and `references/bugbot-triage.md`, with rule 2 summarised.
6. **Lines no rule here touches stay word for word.**

## Examples

| Input | Expected output |
|---|---|
| `tools/pr-watch check --pr 21` on a green, mergeable PR with no threads | `#21 ready`, exit 0 |
| `tools/pr-watch check --pr 21` with a failing `test (node 20)` | `#21 blocked failing check: test (node 20)`, exit 1 |
| `tools/pr-watch check --pr 30 --pr 31` after 30 merged | `#30 merged`, `#31 advance now the frontier` |
| `tools/pr-watch check --pr 999` | `#999 not found`, exit 2 |
| `grep -rn "origin pr\|gt \|watch-pr\|shipping.md" skills/cross-mode/playbooks/babysit.md` | nothing |

## Not shown in the demo

- How long `wait` runs; it stops on the next change of verdict.
