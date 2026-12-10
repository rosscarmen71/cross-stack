# Spec: Jobs /cross-mode does itself

The behaviors of `03-jobs-it-does-itself.html`, one per path, copied word for word from its tree. Every behavior, rule and example is a requirement.

## Behaviors

- **Given** a request for a job that changes the project, **when** it is a bug, **then** it follows playbooks/bug-fix.md and opens a fix PR whose Why gives the cause and whose Tests show the repro failing before and passing after.
- **Given** a request for a job that changes the project, **when** it is a change or something new with one sensible arrangement, **then** it follows playbooks/feature.md, skips the design step with its reason, makes the smallest change and opens one PR.
- **Given** a request for a job that changes the project, **when** pieces have to be arranged, other parts depend on it, and /cross-design's agent playbook answers without changing what the user asked for, **then** it builds that answer and names it under Choices made for you in the PR.
- **Given** a request for a job that changes the project, **when** /cross-design's agent playbook says its answer changes what the user would get, **then** it asks the user right away, keeps building the parts the answer does not touch, and waits for the yes before building that part.
- **Given** a request for a job that changes the project, **when** something is slow, **then** it follows playbooks/perf-issue.md and opens a PR with one number before and after, measured the same way.
- **Given** a request for a job that changes the project, **when** the code is messy and the user wants it tidied, **then** it follows playbooks/refactoring.md and opens a PR that says nothing changes for the user, shows what got simpler and proves it works the same.
- **Given** a request for a job that changes the project, **when** one test fails and the app is what is wrong, **then** it fixes the app as a bug, leaves the test unchanged and opens a fix PR.
- **Given** a request for a job that changes the project, **when** one test fails and the test itself is wrong, **then** a fresh cross-verification-chef repairs it, a second fresh agent reviews the change, and it opens a test PR.
- **Given** a request for a job that changes the project, **when** the user asks for PRs for what /correct left in their folder, **then** it opens one PR for each /correct commit and leaves every other commit out, naming it.
- **Given** a request for a job that changes the project, **when** it is a ❌ critique ticket, **then** it fixes it as a bug, starting from the ticket's proof, and the PR closes the ticket.
- **Given** a request for a job that changes the project, **when** it is a 💡 critique ticket, **then** it does it as a change, a speed-up or a tidy-up, by what the ticket asks, and the PR closes the ticket.
- **Given** a request for a job that changes the project, **when** it is a 🏗️ critique ticket, **then** it opens /cross-design on that ticket and, once the user agrees on a design and asked for a fix, builds it as a PR that closes the ticket.

## Rules

1. **Which playbook.** Bug → `playbooks/bug-fix.md`. A change or something new → `playbooks/feature.md`. Slow → `playbooks/perf-issue.md`. Messy, same behavior → `playbooks/refactoring.md`. One broken test → `playbooks/broken-test.md`. PRs for `/correct`'s fixes → `playbooks/correct-prs.md`. A critique ticket → `playbooks/critique-ticket.md`, which sends it on by its kind.
2. **Settled or shaping.** A job is Settled Work (less is more) unless there is more than one sensible way to arrange the pieces and other parts will depend on the choice. Only then does it follow `skills/cross-design/playbooks/when-an-agent-asks.md` with `Caller: /cross-mode`, `Approved: <the user's request, word for word>`, `Mode: hands-on`, and builds its answer (`principle-shaping-or-settled-work`). Being new is not enough: "make the Save button green" has one sensible place.
3. **A design flaw stays a small fix.** If a bug was caused by the design, the fix stays small, the PR says so in `## Not included`, and the report offers a redesign, which starts only on a yes (`principle-shaping-or-settled-work`).
4. **An answer that changes what the user asked for** waits for their yes; the rest keeps building (`when-an-agent-asks.md` step 5, Hands-on).
5. **Expensive helpers are named, and the agent judges.** `architect` (through `/cross-design`'s agent playbook), `arena` (when an implementation has several valid shapes), `interrogate` (a contested design, before the PR) and `swarm` (coverage, races; it tells the user how many agents and why) are named at their pstack steps with what each is good for, never as must-dos (ticket 61). A small job uses none.
6. **`how`** is used before a feature in code not studied in this chat, before hunting a bug, tidying or speeding up, never for a one-line change or code already studied in this chat (ticket 37). **`why`** is never started: the chat reads the related commits and PRs itself with `git log`, `git blame` and `gh pr view`.

## Examples

| Request | Playbook | PR title |
|---|---|---|
| "the shopping list shows eggs twice" | bug-fix | `fix(shopping-list): show each ingredient once` |
| "make the Save button green" | feature, steps 1–3 and 6–7 skipped with reasons | `feat(editor): make the Save button green` |
| "let people share recipes" | feature, with `/cross-design`'s agent playbook | `feat(recipes): share a recipe with a link` |
| "search is slow with 5,000 recipes" | perf-issue | `fix(search): answer in under a second with 5,000 recipes` |
| "tidy the storage code" | refactoring | `refactor(storage): one file for saving and loading recipes` |
| "test_search fails sometimes", search is fine | broken-test, test repaired | `test(search): stop test_search depending on result order` |
| "test_total fails", the total really is wrong | broken-test → bug-fix, test untouched | `fix(cart): count each item once in the total` |
| "make PRs for what /correct did" (2 of its commits) | correct-prs | two PRs `chore(...)` |
| "fix #31" (❌) | critique-ticket → bug-fix | `fix(shopping-list): reject a negative amount instead of crashing` |
| "do #34" (💡 search ignores accents) | critique-ticket → feature | `feat(search): find "créme" when you type "creme"` |
| "do #33" (🏗️) | critique-ticket → opens `/cross-design` | after the agreed design: `refactor(units): convert units in one place` |

## Not shown in the demo

- The steps inside each playbook are in the Task specs.
- What each PR's parts hold is `04-its-prs.spec.md`.
- The fresh checker and the PR Review come after every outcome that opens a PR.
