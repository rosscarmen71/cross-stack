# Spec: The template and the PR Review

1. `skills/cross-execute/templates/pr.md` exists, with the parts `## Title`, `## Task PR`, `## Fix PR`, `## Plan PR` and `## Never OK`, in that order.
2. Its Task PR block has the nine parts of rule 11 of `../demos/01-prs-you-can-review.spec.md` in order, says every part is open and an empty part is left out, and never uses `<details>`.
3. Its Plan PR block has the ten parts of rule 19 in order.
4. Its title rules match rule 8, including the 72-character limit and plain-words subjects.
5. `## Never OK` lists the five rules of rule 10 word for word, each with one example of a line that breaks it.
6. `opening-a-pr.md` names the template, opens with `--body-file`, never as a draft, and runs the PR Review before opening and after every change.
7. `agents/cross-judge-chef/AGENT.md` has "Reviewing A PR". Its reply is only `- **Result:** ok` or `- **Result:** send back` followed by `- **Broken:**` lines `<rule number> · <the line or file>`.
8. The Verdict Format has the `Tests in plain words` block of rule 14, with `Tested`, `Older tests changed`, `Not tested`, `Broken on purpose` and `Builder Tests`.

| Prepared PR | Expected reply |
|---|---|
| `unclear-in-a-minute` | send back · 1 |
| `not-asked-for` | send back · 2 |
| `no-proof` | send back · 3 |
| `no-before-after` | send back · 4 |
| `jargon` | send back · 5 |
| `good` | ok |
