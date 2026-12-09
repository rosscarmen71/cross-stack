# Spec: Tests that can't be trusted: repaired, never switched off

The detail behind slides 6, 7 and 8 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.slides.html`, and the "the Check" and "something outside" paths of `plan/plan-44/demos/02-a-failing-check-this-run-didnt-cause.html`, which are this Task's pictures. Rules 2, 14 to 19, 24 and 26 of `plan/plan-44/demos/01-old-bugs-and-tests-that-cant-be-trusted.spec.md` hold; this file adds the exact places and forms.

## Behaviors

- **Given** a bad Check with `needed: yes`, **when** the Execution Agent writes the queue, **then** it has one unlabeled entry `E<n>` covering `repair Check O<n>: <what makes it unreliable>`, with an empty `files`, its own `with` verification, and its id in the `waits-for` of every `task` entry that needs that part and of the ship entry.
- **Given** that entry's builder, **when** it starts, **then** its one Actionable Item changes the Verification Layer, so it starts a fresh Verification Handler, which changes only what makes the Check unreliable, and then a Check Review, and it never opens the Check itself.
- **Given** a Check Review that rejects the repair, **when** the entry's part is needed, **then** the repair is undone and a fresh Verification Handler redoes it, with no limit, each as one Tried line.
- **Given** a bad Check with `needed: no`, **when** one repair and, after a rejection, one redo are not approved, or the repaired Check still changes its result over two runs, **then** the entry ends `done` with every repair commit undone, a ticket `Bad test: …` is made, and the Check is Not checked.
- **Given** a bad Check that checks something the project no longer has, **when** the judge says so, **then** no repair is tried: a `dead end` question if needed, a ticket if not.
- **Given** an approved repair, **when** the entry merges into the Plan Branch, **then** the user gets no message, and the Plan PR's `## Checked together` has its `Repaired:` line.
- **Given** a Check that can't run with `needed: yes`, **when** it is written to the log, **then** the Execution Agent writes an `only you` record and adds it to the ship entry's `waits-for`, and after the answer starts a fresh judge to run that Check again.
- **Given** a Check that can't run with `needed: no`, **when** only the user can sort it out, **then** the Execution Agent writes a `news` record saying what they could do, and it is Not checked; with nothing the user can do, there is no record.
- **Given** a Check that can't run because something in the project must change, **when** `needed: no`, **then** it also gets a ticket `Test can't run: …`.
- **Given** a Task's builder whose verdict has a bad Check or a Check that can't run with `needed: yes`, **when** it reads the verdict, **then** it reports `old problem` and waits, as for an old bug.

## Rules

1. **`playbooks/old-problems.md`, `What Happens To Each`,** gains `Bad Check, needed` (rule 14 of the plan's spec), `Bad Check, not needed` (rule 15), `A Check of something the project no longer has` (rule 19), `Can't run, needed` (rule 16) and `Can't run, not needed` (rule 17), replacing the interim `your choice` record of Task 44.1, which is then used for nothing but a refused fix. It also states rule 18, "Never switched off", at the top of the step.
2. **`/cross-execute`, "Handle An Unlabeled Entry",** gains: "**A Check repair:** run `./playbooks/handle-task.md` exactly as for a `task` entry, with one Actionable Item that changes the Verification Layer: the verdict's old-problem block. Its builder never sees the Check."
3. **`handle-task.md` step 4.1** gains one sentence: "For a Check repair of a part the plan doesn't need, start at most one redo after a rejected Check Review; if that is rejected too, undo both and report `done` with `repair not approved`." The step 4.5 `old problem` case of Task 44.2 also covers `bad Check` and `can't run`.
4. **`handle-task.md` step 4.5's** existing `flaky Check` and `moved code` cases add: "when the verdict says `old: yes`, follow the `old problem` case instead".
5. **`handle-verification.md`,** "Steps, For A Verification Entry Run By A Judge", step 5 (a flaky Check or code that moved) adds the same sentence, so an old bad Check found at the final verification becomes a repair entry.
6. **`cross-verification-chef`,** "One change during a run", gains `a Check a verdict marked old: yes · kind: bad Check`, worked like `flaky Check` or `moved code`, and its `moved code` sentence covers code that moved before the run too. It never deletes or skips a Check, and says `stopped` when a repair can't demand the same thing.
7. **`cross-judge-chef`'s `## Old problems`** gains: a Check of something the project no longer has is `kind: bad Check` with `cannot be repaired: <what is gone, and the commit that removed it>`; and for `can't run`, `who can sort it out: you (<one thing to do>) | the project (<what must change>) | nobody now (<why>)`.
8. **The `only you` record** has plan 42's fields, with `What only you can do: <one thing>` in place of `What was tried`, and `Does the plan wait: yes, because <why the plan needs it>`. After the answer, the Execution Agent starts a fresh judge for that Check only, on the Plan Branch's tip; if it still can't run, a new `only you` record follows.
9. **`shipping.md`** fills the Plan PR's `## Checked together` with rule 26's `Repaired:` lines from `old-problems.md`, after plan 36's result and `Tests in plain words`.
10. **The ticket template** gains the `Bad test:` and `Test can't run:` examples, with `## Why it wasn't fixed now` saying the repair that was tried and why it was not approved, or what must change.
11. **`docs/when-it-asks-you.md`** gains: "Only you can get a Check the plan needs running, such as by signing in · always", "A Check the plan needs can't be repaired · always", and under "You are told, not asked": "only you could get a Check the plan doesn't need running". It also says a repaired Check is never asked or told about.

## Examples

| Situation | Result |
|---|---|
| O3 "the confirmation email is sent", bad Check (waits a fixed second), needed by Task 7.2 | `E2 · repair Check O3: waits a fixed second`; Task 7.2 waits for E2; a Verification Handler waits for the email instead; the Check Review says `approved`; the judge runs it twice, both pass; no record; `Repaired:` line in `## Checked together` |
| The same Check, not needed; the first repair widens the timeout and is rejected, the redo does the same and is rejected | E3 ends `done` with both repairs undone; `Bad test: the receipts page loads`; `Q<k> · O<n> · news`; Not checked |
| Five Checks open files deleted by commit `9c1d2e` before the run; not needed | One old problem; `cannot be repaired: the files were deleted in 9c1d2e`; no repair entry; one ticket `Bad test: 5 tests open files that were deleted`; one Not checked line |
| The same, but a Task needs one of those parts | `Q<k> · O<n> · dead end`; the plan waits |
| "the calendar syncs" can't run, the Google sign-in expired, the plan writes to the calendar | `Q<k> · O4 · only you` with "sign in to Google Calendar in the test browser"; the ship entry waits; after "done", a fresh judge runs it again |
| The same, not needed | `Q<k> · O4 · news` with what the user could do; Not checked; no ticket |
| "prices come from the supplier" can't run, the supplier's test server is down, not needed | No record; Not checked; no ticket |
| A Check can't run because `test/fixtures/supplier.json` was never committed; not needed | It is a bad Check (something of the layer is missing), not `can't run`: one repair and one redo, then a ticket |

## Not shown in the demo

- What a Verification Handler changes to make a Check reliable: its own work, within `principle-never-weaken-a-check` and plan 34's Check Review.
- How the scripted user of practice run 2 "signs in": a token file appears in the test home.
