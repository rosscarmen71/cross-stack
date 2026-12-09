# Spec: /cross-plan writes a plan while others are unfinished

## Behaviors
- <b>Given</b> /cross-plan is writing a plan, <b>when</b> it contradicts another unfinished plan and you pick the other plan's side, <b>then</b> this plan is corrected before you approve it, and the other plan is not touched.
- <b>Given</b> /cross-plan is writing a plan, <b>when</b> it contradicts another unfinished plan that is not being built and you pick this plan's side, <b>then</b> the other plan is corrected before this one is approved, and gets a dated line in its road map evolution saying what changed and why.
- <b>Given</b> /cross-plan is writing a plan, <b>when</b> it contradicts a plan being built and you pick this plan's side, <b>then</b> the plan being built is never changed, and this plan lists it in Depends-on Plans and changes that part back itself.
- <b>Given</b> /cross-plan is writing a plan that fits with every unfinished plan, <b>when</b> it uses nothing another unfinished plan adds and you name no plan, <b>then</b> its Depends-on Plans list says <code>- none</code>, even if other plans edit the same files.
- <b>Given</b> /cross-plan is writing a plan that fits with every unfinished plan, <b>when</b> it uses something an unfinished plan adds and that makes no loop, <b>then</b> that plan goes on its Depends-on Plans list with the reason, and approving the plan approves the list.
- <b>Given</b> /cross-plan is writing a plan that fits with every unfinished plan, <b>when</b> listing a plan it uses would make two plans wait for each other, directly or through others, <b>then</b> the loop is drawn for you, you pick which plan gives way, and that plan is changed so the loop is gone before this one is approved.

## Rules
- "Unfinished" means every plan in `plan/` whose status is not `done` or `discarded`.
- For each, /cross-plan reads its goal, final verification, `How`, its list of what it changes from before, and its Road Map, in step 2, after the delta is found.
- Two plans contradict when both cannot be true once both are built: one shows 3 options and the other 5, one deletes a file the other changes, one keeps a step the other removes. Two plans that change the same file in ways that fit together do not.
- New words and big decisions are compared as plan 26's `domain-modeling` rule says, not again here.
- Every question offers a recommendation and says why.
- The list holds plans whose output this plan uses and plans the user names. Plans that only edit the same files never go on it.
- Loops are found by `tools/plan-waits check <id>`, through any number of plans.
- When the user drops a plan being written, it becomes `discarded`, and the questions of demo 01's first branch are asked about every plan that needed it.
- When /cross-plan starts, `plan-waits reminders` runs, and every unanswered question about a dropped plan is asked first.

## Examples
| Input | Expected output |
|-------|-----------------|
| Writing plan 33 "the demo menu shows 5 ideas"; unfinished plan 32 says "at most 4 ideas" | "Plan 33 and plan 32 can't both be true: 5 ideas or at most 4. I recommend plan 32's, because …. Which wins?" |
| Writing plan 32, which uses the `tools/plan-waits` command from plan 31, still unfinished | `- plan 31 (Plans that wait for each other): uses tools/plan-waits.` |
| Writing plan 32, which plan 31 already lists, and 32 uses something 31 adds | The loop 31 → 32 → 31 is drawn, and the user picks which plan gives way. |
| Writing plan 32, which only edits the same file as plan 31 | `- none`. Nothing is asked. |

## Not shown in the demo
- The exact wording of the questions.
- How a corrected plan is shown to the user: as a before-and-after of the changed lines, in the Plan View.
