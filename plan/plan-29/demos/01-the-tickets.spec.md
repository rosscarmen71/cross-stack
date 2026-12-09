# Spec: The tickets /cross-critique gives you

## Behaviors
- **Given** a finished run on a GitHub project with problems worth fixing, **when** the run ends, **then** there is one parent issue titled `Critique: <what it looked at>` and one sub-issue for each problem, ordered worst first, with no labels.
- **Given** the parent issue, **then** it has, in this order: what it found (the count of each kind and the worst one in one sentence), a line telling the user to close what they don't want, what it tried (one row for each of the 12 kinds of attack, with its result, "couldn't check" or "skipped" and why), the hunches, and what it left out on purpose.
- **Given** a sub-issue, **then** it starts with the kind's icon (❌, 🏗️ or 💡) and has these sections in this order: Why it matters, What's broken (or badly designed, or could be better), Proof, Root cause, The same mistake elsewhere, Blast radius, A better way (a suggestion).
- **Given** a ❌ sub-issue, **then** Proof has numbered steps, what happened and what should have happened, and a line saying a second, fresh agent got the same break from those steps.
- **Given** a 🏗️ sub-issue, **then** Proof names the exact places and the real trouble they caused, A better way is the one suggestion `/cross-design` gave, and a line says `/cross-design` was asked and said it is a problem.
- **Given** a 💡 sub-issue, **then** Proof names what professionals do, the trusted source by name, and what the user would gain.
- **Given** a run that finds nothing worth a ticket, **when** it ends, **then** the parent issue still exists, says 0 problems, and has what it tried, what it couldn't check and its hunches, with no sub-issues.
- **Given** a run that stops before the end, **then** the parent issue is marked unfinished at the top, names the kinds of attack it got through and the ones it never reached, and holds a sub-issue for each problem proven so far, in the order found.
- **Given** the user closes a sub-issue, **when** /cross-critique runs again on the same code and that problem has not been fixed and broken again or got clearly worse, **then** no new sub-issue is made for it.

## Rules
- A sub-issue can be read in about a minute.
- Problems with the same cause share one sub-issue.
- A kind of attack it could not check is listed as "couldn't check", never as fine.
- A hunch has no sub-issue. It is one line on the parent issue.
- A problem not worth fixing gets no sub-issue. When it was looked at and left out, it may be one line under "Left out on purpose".
- On a public project, a security risk a stranger could really use is not on GitHub. The parent issue does not describe it.
- Without GitHub, the same parent and sub-issues are Markdown files in `critique/<nn>-<slug>/`, with `00-parent.md` first, and `critique/` is in `.git/info/exclude`.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-critique src/shopping`, where "-3 eggs" blanks the list | A ❌ sub-issue "A negative amount crashes the shopping list" with the 3 steps, the error, and "amount refused, list unchanged" as what should have happened |
| Units are copied into 6 files and 3 commits fixed a missed copy | A 🏗️ sub-issue naming the 6 files and 3 commits, with /cross-design's "keep all units in one file that the other 6 use" |
| Passwords are stored as typed | A 💡 sub-issue naming hashing, the OWASP Password Storage Cheat Sheet, and "a stolen copy gives away no passwords" |
| A messy file that works and nobody changed in a year | No sub-issue. At most one line under "Left out on purpose" |
| `/cross-critique src/settings` with nothing worth fixing | A parent issue with 0 problems, the attack table and 1 hunch |

## Not shown in the demo
- Real GitHub: the demo is a pretend page with made-up numbers.
- The `critique/` folder used when there is no GitHub, and the private security file.
- How "worst" is judged. It is the same judgment as "worth a ticket": how badly it hurts someone or costs the user time.
- Running again and skipping closed problems is only described in a note, not shown.
