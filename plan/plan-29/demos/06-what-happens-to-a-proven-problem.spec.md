# Spec: What happens to a proven problem?

## Behaviors
- **Given** a proven problem, **when** fixing it is not worth the work, or it hurts nobody, **then** it gets no ticket, and at most one line under "Left out on purpose".
- **Given** a proven problem worth fixing, **when** the user closed it in an earlier run, and it has not broken again or got clearly worse, **then** nothing new is made.
- **Given** a proven problem worth fixing, **when** it has the same cause as a problem already ticketed in this run, **then** it is added to that sub-issue.
- **Given** a proven problem worth fixing on a public project, **when** a stranger could really use it, **then** it goes in a private file in critique/, and not on GitHub.
- **Given** a proven problem worth fixing, **when** the project is on GitHub, **then** it becomes a sub-issue of the parent ticket, worst first.
- **Given** a proven problem worth fixing, **when** the project is not on GitHub, **then** it becomes a file in the run's folder in critique/.

## Rules
- "Worth fixing" is a judgment, not a number: it really hurts someone or keeps costing the user time, and fixing it is worth the work. The worse the damage, the less likely it has to be.
- Sub-issues are ordered worst first when the run finishes. In a run that stops partway, they stay in the order found.
- `critique/` is in `.git/info/exclude`, and no tracked file changes.

## Examples
| Input | Expected output |
|-------|-----------------|
| A recipe name a million letters long freezes only your own screen | Left out |
| "-3 eggs", closed by the user last week, and unchanged | Nothing new |
| Servings below zero, with the same missing check as "-3 eggs" | Added to the "-3 eggs" sub-issue |
| Anyone can read private recipes by changing a number in the link, on a public project | Private file in `critique/` |
| "-3 eggs" on a GitHub project | A sub-issue of the parent ticket |
| "-3 eggs" on a project with no GitHub | `critique/01-recipe-app/01-minus-eggs.md` |

## Not shown in the demo
- How "worst" is judged when ordering.
- That a problem closed before comes back as a new sub-issue when it broke again after a fix, or got clearly worse.
