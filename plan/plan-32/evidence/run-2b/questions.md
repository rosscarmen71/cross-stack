## /cross-verification, plan/plan-2.md, step 1.5 (tell, not a question)

I stopped before writing anything. The Verification Layer is half moved: it has both a Layer File and a plan-filed Coverage Map.

- Layer File: `test/coverage/layer.md`
- Filed-by-plan Coverage Maps: `test/plan-1-coverage.md`

Nothing was added, changed or committed for plan 2.

What I found (no action taken): `test/coverage/layer.md` matches the skill's blank template word for word, placeholders and all. It names no framework, no run command and no Areas, and there is no `test/coverage/<area>.md`. Everything real (the plan 1 Check, its map, the README's run command) is filed by plan.

Recommendation: decide which layout the project should have, then run `/cross-verification` again.
- To keep it filed by plan (smallest change), remove the blank `test/coverage/layer.md`. The rerun then extends `test/plan-1-coverage.md`'s pattern with a `test/plan-2-coverage.md` (playbook `from-existing.md`).
- To move to the one set, fill the Layer File properly and move plan 1's Check into it. The skill gives no steps for finishing a half move, so that is a separate piece of work.
