# Spec: A day with /cross-mode

The full text behind `01-a-day-with-cross-mode.html`. Every behavior, rule and example is a requirement. Words in capitals (`Job PR`, `Job Branch`, `PR Review`, `Check Review`, `Task PR`) mean what `GLOSSARY.md` and plans 34, 36, 38 and 43 say. "pstack" means pstack 0.15.36 at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (marketplace commit `05b49176`), the version plan 22 adapted.

## Behaviors

- **Given** the user types `/cross-mode <request>`, **when** the chat reads it, **then** its first message says, in its own words, the user's goal, the problem they are solving and, if the job changes the project, the smallest change it expects, and it starts without waiting for a reply.
- **Given** a request that could mean two really different things (a wrong guess would build the wrong thing, such as who can see a shared recipe), **when** the chat has said what it understood, **then** it asks that one question, with its recommendation, and starts once it has the answer. Every smaller choice it makes itself and lists in the PR's `## Choices made for you`.
- **Given** a request about work that exists only in the user's folder (uncommitted, or committed and not pushed), **when** the job would start from GitHub's main, **then** the chat says so and asks whether to include that work, because leaving it out builds on the wrong code and taking it in may pull in unrelated changes.
- **Given** `/cross-mode` was typed once in a chat, **when** the user sends any later request in that chat, **then** it is handled by `/cross-mode` too, until the user says stop or starts a new chat.
- **Given** the project has Job PRs, **when** `/cross-mode` starts, **then** it first runs `tools/pr-watch check --jobs` and handles what it prints, as `job-pr`'s "After It Opens" says (plan 43), before the request.
- **Given** a job that changes the project is finished, **when** its fresh checker and the PR Review both said `ok`, **then** the chat ends with one Job PR and its link, and the final report opens with the user's goal.
- **Given** a job is unfinished, stuck or failed its checker, **when** the chat stops, **then** no PR is opened, and the chat says what is wrong, what was tried and where it is stuck.
- **Given** the user stops for the day before the job is done, **when** they say so, **then** the unfinished work is committed on its Job Branch (never pushed) with a note `.cross-worktrees/scratch-<branch>/resume.md` saying what is done, what is next and what was tried, and no PR is opened. A later "carry on" in any chat with `/cross-mode` starts from that note.
- **Given** a question about the project, **when** the chat answers it, **then** it changes nothing, makes no branch and no PR, and the answer has a picture plus text.
- **Given** a request whose door is in the table of `02-where-a-request-goes.spec.md`, **when** it is the door this request asks for, **then** the chat says one line, "Opening /<door> on <what>…", reads that door's `SKILL.md` and follows it, with no question first.
- **Given** a job is under way, **when** it would like another door (such as `/cross-design` during a feature), **then** the chat offers it in one message ending "(yes/no)" and starts nothing until the user answers, as `rules/cross-doors.md` "Offers" says.
- **Given** a request to write a plan or start a map, **when** the chat reads it, **then** it never opens or offers `/cross-plan` or `/cross-map`; it says `/cross-mode` doesn't write plans or maps and offers to do the job itself.
- **Given** a claim in any reply or PR, **when** it is written, **then** the same sentence says whether it was measured, worked out or guessed.
- **Given** the user's idea looks bad to the chat, **when** it answers, **then** it says so with its reason, once, and then does what the user decides.
- **Given** a next step cannot be undone (a force-push to a shared branch, a deploy, deleting data, a message to a person, publishing a security problem), **when** the chat reaches it, **then** it stops and asks first.

## Rules

### What /cross-mode is

1. **One job.** "Do any job in the user's in-depth way" (`rules/cross-doors.md`). You say what you want in plain words. It finds the right way to do the job, owns it until it's finished, and proves that it works. You decide what you get, and it handles how. A small job stays small, and "done" always comes with proof. It has failed if it turns small jobs into big ceremonies, or says "done" when it isn't (ticket 54).
2. **Copy pstack as closely as possible,** unless a decision on the map says otherwise. Its working rules, principles index, reply rules, comment rules and its playbooks for bug fix, feature, perf issue, refactoring, investigation and opening a PR come from pstack's `poteto-mode`, edited only where this stack decided differently or where a name is Cursor's. The differences are listed in `skills/third-party/pstack/ADAPTED.md`.
3. **It never opens `/cross-plan` or `/cross-map`,** never offers them, and never merges into the project. Only the user merges a Job PR (plan 43).
4. **It reads `principle-work-like-a-professional`** at its start (the line already in `skills/cross-mode/SKILL.md`), and tells every agent it starts to read it too.

### The rules it always follows (the ones the user would notice)

5. It starts by saying what it thinks the user wants, and its final report opens with that too, except after a fully specified one-line edit.
6. It never says "done" without trying the real thing: the real page, the real command or the real skill, the way the user would (`principle-prove-it-works`).
7. It says whether something was measured, worked out or guessed.
8. It doesn't ask the user what it can find out itself. A question whose answer can be seen by running something is settled by a throwaway try in a scratch folder, not asked.
9. It says honestly when it thinks an idea is bad ("No is an acceptable answer", pstack).
10. It always stops before something that can't be undone.
11. Plain words, and a picture whenever it explains something.

### Helpers and checking

12. **Helpers on purpose.** It does the work itself unless it can name what a helper makes clearly better, such as a big change whose reading would fill the chat, or separate parts that share no files. Code-writing helpers are `cross-mode-chef` agents, in place of pstack's `poteto-agent`, fresh for every new piece of work (`principle-use-helpers-on-purpose`).
13. **The maker never has the last word.** Every finished job is checked by a fresh agent before the PR Review, except a change to only wording, such as a typo (ticket 66). After a fix that didn't help, a fresh `cross-mode-chef` takes the next try, with the list of what was tried (`principle-maker-never-has-the-last-word`).
14. **Tests.** The maker may add tests, never change or delete existing ones. When a job needs an existing test changed, it goes through `playbooks/broken-test.md` steps 3 and 4: another agent changes it and a second fresh agent reviews it.
15. **No limit on tries.** Each fix proves its cause first; two fixes that failed on one assumption mean that assumption is tested before a third (`principle-attack-the-premise`). It asks the user only at a real dead end, saying exactly why (ticket 49).

### Its PRs

16. Every job that changes the project ends in one Job PR, by `skills/job-pr/SKILL.md`, with the special parts of `04-its-prs.spec.md`. A second bug found on the way gets its own Job PR, after the first, and no ticket.

## Examples

| Request in the chat | What the user gets |
|---|---|
| "The shopping list shows eggs twice" | PR #21 with the cause in `## Why` and a test that failed before and passes after; the second bug ("Eggs" vs "eggs") in PR #22 of its own |
| "Make the Save button green" | PR #23 with only Why, What you'll see (screenshots), Risk and Choices made for you; no design step, no contest, no extra helpers beyond the checker and the PR Review |
| "Let people share recipes" | one question (who can open a shared recipe), then PR #24 with the small choices listed |
| "Search is slow with 5,000 recipes" | PR #25 with one number before and after, measured the same way |
| "Tidy up the storage code" | PR #26 that says nothing changes for you and shows what got simpler |
| "How does the shopping list get built?" | an answer with a picture, no branch, no PR |
| "Find everything wrong with recipe-box" | "Opening /cross-critique on recipe-box…", then that door's steps |
| "fix #31" (a ❌ critique ticket) | a fix PR whose Why says `Closes #31` |
| "and #33" (a 🏗️ critique ticket) | "Opening /cross-design on ticket #33…" |
| "test_search fails every now and then" | PR #27 from the broken-test steps, the test repaired by another agent and reviewed |
| "make PRs for what /correct did" | one PR for each /correct commit, other commits left out and named |
| "make a plan for dark mode" | no plan; "/cross-mode doesn't write plans or maps. Want me to just build dark mode?" |

## Not shown in the demo

- The project, the numbers, the PR numbers and the tickets are made up.
- What each PR looks like is `04-its-prs.html`; where each request goes is `02-where-a-request-goes.html` and `03-jobs-it-does-itself.html`.
- The fresh checker, the PR Review and the Check Review happen before anything reaches GitHub, so the chat only names their verdicts.
- The catch-up at the start and the "stop for the day" note are described above, not drawn.
- How long each job takes is not shown.
