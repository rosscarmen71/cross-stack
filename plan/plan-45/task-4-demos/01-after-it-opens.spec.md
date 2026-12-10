# Spec: After the Map PR opens, file by file

What Task 45.4 builds. The behavior is moment 3 of `../demos/01-the-map-pr.html`, paths 7 and 8 of `../demos/02-what-a-chat-does-with-its-words.html`, and slides 5 and 6 of `../demos/03-today-and-after.slides.html`, with their specs. Made with the spec playbook, because these are skill files and a hook with nothing beyond those demos to look at.

## Behaviors

- **Given** the user merged Map PR #7 on GitHub while no chat was open, **when** the next `/cross-map` chat in that project starts, **then** before anything else it says "Merged while you were away: docs(map): Recipe sharing #7…", deletes the branch on GitHub and locally, and says how far behind the user's folder is.
- **Given** a Map PR closed without merging and the user answered "keep it for later", **when** a later chat on that map has entries the user said yes to, **then** it runs `gh pr reopen`, says so in one line, and adds them to it.
- **Given** a comment "call it Shared Link, not Share Link" on an open Map PR, **when** a map chat catches up, **then** the word is renamed in the same PR, the checker step is skipped as for any Map PR, the PR Review runs, the reply shows before and after, and the ticket that settled the word gets one comment saying what changed.
- **Given** a comment "actually anyone should see shared recipes" on an open Map PR, **when** a map chat catches up, **then** it replies "This reopens [Grill: Who can see a shared recipe?](…)", changes nothing, and asks the user in the chat whether to reopen it; only on yes does it follow "When A Decision Was Wrong".
- **Given** an open Map PR #9 holding record 0014, **when** main moves with another record 0014, **then** the PR takes in `origin/main`, `0014-…` becomes `0015-…` with every link to it in the branch and the description updated, in one commit `renumber: 0014 → 0015`, and `## Bad news` says so.
- **Given** an open, unchanged Map PR, **when** the user says "merge it" in a map chat, **then** the chat runs `gh pr merge <n> --merge` and the hook allows it.
- **Given** any chat (a map chat, `/cross-plan`, `/cross-design`), **when** `domain-modeling` is about to save the word "Share Link" and an open Map PR defines it differently, **then** it shows both and asks which is right before saving anything.
- **Given** a plan ticket on a map with an open Map PR, **when** `/cross-plan` writes the plan, **then** its `context` has `- [order] The map's decisions wait in [docs(map): Recipe sharing](<link>); merge it before building this plan.`

## Rules

1. **`skills/cross-map/SKILL.md`** steps 2.1 and 3.1 each start with one sentence: "First, catch up on Map PRs as `playbooks/map-pr.md` "Catching Up" says." No other line.
2. **`skills/cross-map/playbooks/map-pr.md`** gains: **Catching Up**: run `<skill-dir>/../../tools/pr-watch check --jobs`; handle every event of a `cross/job-map-…` PR as job-pr "After It Opens" says, with the rules below; name every other Job PR's event in one line, leave it for its own skill, and never log it as handled. **After It Opens** (replacing 45.3's one line): a kept PR is reopened by the next chat with entries (path 8); a clear request to reword or remove an entry is made in the same PR, the PR Review runs again, and the settling ticket gets one comment; a comment that changes a decision gets the reply of the Behaviors and waits for the user's yes in the chat; "merge it" follows job-pr rule 11; when main moves, take in `origin/<default branch>` and renumber any clashing record as demo 01's spec says. After a chat adds to a Map PR, it runs `pr-watch wait --jobs` in the background as job-pr says. The playbook stays at most 90 lines.
3. **`skills/cross-map/playbooks/plan.md`** gains one step after step 4: "If the map has an open Map PR, also add `- [order] The map's decisions wait in [<PR title>](<PR link>); merge it before building this plan.`" No other line.
4. **`skills/domain-modeling/SKILL.md`**, "Record words where they wait", gains one bullet after the two that exist: "**Words waiting in a Map PR:** before saving a word or record, with or without a plan, read the glossary entries and records waiting in every open Map PR (`gh pr list --state open --json headRefName` for heads starting `cross/job-map-`, then `git diff origin/<default branch>...origin/<branch> -- '*GLOSSARY*.md' docs/adr/` after `git fetch`). If one defines the term differently or has a decision that clashes, ask the user which is right first. With no GitHub remote, read the local `cross/job-map-…` branches not yet merged." No other line.
5. **The hook** gains: `git merge origin/<default>` (with only `--no-edit` or `-m <msg>`) while the current branch is `cross/job-map-…`, `<default>` read from `git symbolic-ref refs/remotes/origin/HEAD`; `git push origin --delete <map branch>` (and `:<map branch>` stays refused); `gh pr merge <n> --merge` when `gh pr view <n> --json headRefName` answers a head starting `cross/job-map-` (refused when `gh` fails, with no number, or with `--squash`, `--rebase`, `--admin` or `--auto`); writes to `<git common dir>/cross/job-pr-events.md`. Every other rule stays.
6. **`docs/branches.md`** gains one sentence after plan 43's part on Job Branches: "A map's Job Branch, `cross/job-map-<date>-<map>`, stays open across chats as the map's one PR, and the next chat after a merge starts a new one."
7. **Lines no rule here touches stay word for word** in every changed file.

## Examples

| Input | Expected output |
|---|---|
| `pr-watch check --jobs` prints `merged:7 · #7 cross/job-map-2026-12-09-recipe-sharing → main · merged · you · <url>` at the start of a map chat | the chat's first message says it was merged; `git ls-remote --heads origin 'cross/job-map-*'` no longer lists it |
| `pr-watch check --jobs` also prints `comment:… · #12 cross/job-verification-… · comment · you` | one line naming #12 as news for `/cross-verification`; no line for it in `job-pr-events.md` |
| Hook: `git merge origin/main --no-edit` on `cross/job-map-x` (`origin/HEAD` → `main`) | exit 0 |
| Hook: `git merge origin/feature` on `cross/job-map-x` | exit 2 |
| Hook: `git push origin --delete cross/job-map-x` | exit 0 |
| Hook: `gh pr merge 9 --merge` (#9's head `cross/job-map-…`) | exit 0 |
| Hook: `gh pr merge 9 --squash` | exit 2 |
| Hook: `gh pr merge 12 --merge` (#12's head `cross/job-verification-…`) | exit 2 |
| `grep -c "cross/job-map-" skills/domain-modeling/SKILL.md` | at least 1, in "Record words where they wait" |

## Not shown in the demo

- The 60-second wait of `pr-watch wait`, which is plan 38's.
