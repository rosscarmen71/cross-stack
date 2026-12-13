### Opening a PR

Invoked at the end of every other playbook.

**Worktree.** Work in the Job Branch's worktree, made as `../../job-pr/SKILL.md` "The Job Branch" says, before the first change. Helpers work in it too. Multiple `Task` calls on the same branch each get their own worktree, or `git fetch && git reset --hard origin/<branch>` between them. Snarled worktree: reset from main, redo minimally.

**Commits.** Commit liberally. Rebase into small, ordered commits before opening PRs. Order them to tell the story. Amend when the fix belongs in a just-made commit. New commit when separable. Commit bodies don't restate the subject.

**PRs.** Before the commit, tidy the diff: remove what a careful person on this project would not write: comments that only narrate, checks for things that cannot happen inside trusted code, loose types such as `any`, and style that does not match the file around it. Run `/no-comments` before review. Write every PR title, description, and commit body with `/technical-writing` (every layer except Diátaxis, and apply the STE vocabulary rules: one word per action, keep articles, a plain verb over `-ing` where one works), then apply `/unslop`.

**Titles.** Conventional Commits `type(scope): subject`, no trailing period. Type, scope and subject as `../../job-pr/SKILL.md` says, with the special parts of `## Its Job PR`.

**Descriptions.** The PR body is a one-minute briefing, not a lab notebook, for a reviewer who has the diff. Its parts are as `../../job-pr/SKILL.md` says, with the special parts of `## Its Job PR`.

**Forge.** Use `gh`, as `job-pr` says. Open the PR ready, never as a draft.

**Size and stacks.** One job, one PR. A bug found on the way is its own job and PR, stacked only when it needs this job's change.

**Babysit.** Opening a PR starts only `tools/pr-watch wait --jobs` in the background, as `job-pr` says. Post the URL. Looking after a PR on request is a long job.

A helper never opens a PR.

**Checking and opening.**

1. A fresh `cross-judge-chef` briefed "check a /cross-mode job", with the user's request word for word, the Job Branch and its worktree. None for a change to only wording [principle-maker-never-has-the-last-word].
2. Fix each `send back`, then check again, with no limit.
3. Write the description in the Job Branch's scratch folder, as `pr.md`.
4. The PR Review, as `job-pr` says: a disputed line is deleted, never reworded, and after 3 more fresh reviewers the user is asked.
5. Push the Job Branch and open the PR.
6. Start the watcher.
7. The final reply, opening with the user's goal.
