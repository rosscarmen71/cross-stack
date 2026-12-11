### PRs for /correct's fixes

**Only when the user asks.** `/correct` makes one local commit per mistake and pushes nothing, and it does not change. This playbook turns those commits into one Job PR per mistake, so the user can refuse one and keep another. No PR holds a commit that is not `/correct`'s, or a file from the user's folder that no `/correct` commit made. The user's folder stays as it is.

1. **List the commits** on the current branch that are not on GitHub's default branch: `git fetch origin`, then `git log origin/<default>..HEAD`. A commit that adds a guard (a structure change, a type, a lint rule, a check or a test, as `/correct` orders them) together with a row in the agent instruction file's rule table is `/correct`'s. Any commit you are not sure about is left out and named. With no such commits, make no branch and no PR, and say in one line that there is nothing of `/correct`'s to turn into a PR.
2. **Show the list and start.** One message lists each commit, marked "`/correct` · PR" or "left out" with why. Don't wait for an answer.
3. **One Job Branch for each `/correct` commit,** started from GitHub's main as `../../job-pr/SKILL.md` says. `git cherry-pick` the commit. If it doesn't apply cleanly, make the same guard again on the new base with the smallest change, and say so under `## Choices made for you`. When two commits add a row to the same rule table, each PR adds only its own row.
4. **The job's checker proves the guard again:** a fresh `cross-judge-chef` shows it failing on the code before one of the fixes `/correct` cited and passing now, and that goes in `## Tests` [principle-maker-never-has-the-last-word].
5. **Open each PR** with `opening-a-pr.md`, as the "`/correct`'s fix" kind of `## Its Job PR`. Its `## Why` says "This is one of <n>. **You can refuse this one and keep the others.**", names the mistake in plain words, and links each time it happened, from `/correct`'s commit message or the rule-table row.
6. **Report** the PR links, what was left out and why, and that the folder is unchanged: `/correct`'s commits are still there, and once the PRs are merged, main already holds them.

Without a GitHub remote, each Job Branch is ready locally, and you say why there is no PR.
