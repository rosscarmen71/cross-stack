# Spec: Fixes that don't give up, and questions that reach you right away

The detail behind slides 1 and 2 of `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html` and the tree `plan/plan-42/demos/03-when-a-fix-fails.html`. Rules 1 to 12 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md` hold; this file adds the exact forms.

## Behaviors

- **Given** a builder at a verification point with a `problem` verdict, **when** it makes a fix, **then** its notes hold the runtime evidence of the cause (output before and after) before the fix commit, and the fix changes every place in its files where the same fault appears.
- **Given** a fix whose next verdict shows the same failures, **when** the builder has reverted it, **then** its report is `T<n>: handover` with `Handover: after a failed fix, at <revert commit>, verdict problem`, the last verdict word for word, and the full Tried List.
- **Given** the Execution Agent receives a `handover` report with reason `failed fix`, **when** it acts on it, **then** the entry stays `running` and a fresh `cross-execute-sub-chef` starts with the brief of `handle-task.md` step 1 plus the Handover block.
- **Given** a fresh builder taking over after a failed fix, **when** it starts, **then** it checks the branch tip is the Handover's commit, goes on at the same verification point's fix loop, and does not rerun the items already done.
- **Given** the final verification's fix loop, **when** a fix sub-agent's fix did not help, **then** the next fix sub-agent's brief holds the whole Tried List and the latest verdict, and the loop goes on with no count.
- **Given** a `needs-human` record written to the queue file, **when** the main agent's `tools/run-questions wait` is running, **then** the command ends, prints the new record, and the main agent shows it to the user before it does anything else.
- **Given** the user's answer, **when** the main agent passes it on, **then** it reaches the Execution Agent with SendMessage, the record gains `- **Answer:** <the answer, word for word>`, and the Execution Agent starts a fresh builder with the record, the answer and the Tried List.
- **Given** the Execution Agent has ended because nothing else could move, **when** the user answers, **then** the main agent resumes it with the answer, as today.

## Rules

### The fix loop in `handle-task.md` step 4.5

1. It has no count. It replaces "A verification point gets the fix attempts in your brief in total" and every "This counts as one fix attempt" with "Add a line to the Tried List".
2. Its steps, in order:
   1. **Prove the cause, then fix** with `./bug-fix.md`, working only from the verdict. Commit the fix. (`principle-fix-root-causes`)
   2. **Run a new verification** and compare its verdict with the one before it.
      * Pass: go on to the next item.
      * Fewer failures, or a different problem: the fix helped. Keep it, end its Tried line with `kept`, and go on fixing.
      * The same failures: the fix did not help. Undo it with `git revert`, end its Tried line with `undone`, and report `handover` (step 5.4) with reason `failed fix`. A fresh builder makes the next fix. (`principle-maker-never-has-the-last-word`)
   3. **The Tried List.** One line per fix, test of an assumption, or replanning, in the form of rule 3. Every new fix must differ from every line in the cause it addresses or in its approach.
   4. **Test a shared assumption.** When two lines marked `undone` rest on the same assumption, test that assumption with runtime evidence before any third fix, and add the result as a line. (`principle-attack-the-premise`)
   5. **Help only when the fix needs it:** `/cross-design` for a design choice other parts depend on, `arena` for more than one good way, `interrogate` for a fix hard to change later. (`principle-use-helpers-on-purpose`)
   6. **Replan before giving up.** When nothing new is left, plan the failing part a different way that keeps everything fixed, add `replanned: <the new way>`, and build it (`./task-decompose.md`, "Changing The List").
   7. **Dead End.** When the replanned way also fails and nothing new is left, report `needs-human` of kind `dead end`. With proof that it cannot be done, report kind `can't be done` at once, with the command and its output. Start no later item that needs this one. Never change the plan, a Sub-plan or a Check, and never call the work finished.
3. Plan 40's "Running out of room" sub-step keeps "Never do this inside the fix loop": the `failed fix` handover is the only handover inside the fix loop.

### The Handover block (plan 40), for a failed fix

```md
- **Handover:** after a failed fix, at <the revert commit>, verdict problem
  - **Last verdict:** <word for word>
  - **Done:** <items>
  - **Left:** <the item being fixed, then the rest, in order>
  - **Tried:** <the whole Tried List>
  - **Choices made:** <each, and why, or "none">
  - **Builder Tests:** <each file added or changed, or "none">
  - **Worth knowing:** <what is not in a commit, or "nothing">
```

Plan 40's step 8 "When You Take Over" gains one sentence: "After a failed fix, go on in step 4.5's fix loop at the same verification point, with the last verdict and the Tried List."

### `bug-fix.md`

4. Step 2 ends: "Before the fix, write down the cause you proved and the assumption it rests on: they are the `cause` and `assumption` of your Tried line."
5. Step 3 adds: "Fix it everywhere the same fault appears: search your files for the same pattern. A place outside your files goes through `needs-files` (`./handle-task.md`)."
6. The report gains the Tried line it added.

### `handle-verification.md`

7. Step 5: "This counts as one fix attempt" becomes "Add a line to the Tried List".
8. Step 6.1: the fix sub-agent's brief also holds the whole Tried List of the entry.
9. Step 6.3: "Repeat up to the fix attempts in the Run Settings. When they run out, mark the entry `needs-human` and write its record." becomes "Repeat until a verification passes, or a fix sub-agent reports a Dead End or proof that it cannot be done. Then mark the entry `needs-human` and write its record, with the Tried List."

### `/cross-execute` and `cross-execute-chef`

10. `cross-execute-chef`'s `Fix attempts` row is deleted. No other row changes in this Task.
11. Step 2.2 no longer passes "fix attempts" to the Verification Handler. `/cross-verification` keeps its own default for its disputes.
12. Step 3.2.4: the record is written as soon as the report arrives, and shown right away by the main agent (rule 15). "Once nothing else can start and nothing is running, finish with one report to the main agent that lists every record" stays as the way to end. "Guidance for the work: resume the same Execution Sub-agent with the answer … It gets a new set of fix attempts." becomes "Guidance for the work: start a fresh Execution Sub-agent with the brief of `handle-task.md` step 1, the record, the answer and the Tried List, and mark the entry `running`."
13. Step 3.2.5: "When the fix attempts in the Run Settings run out, or a verdict says a Check contradicts the plan" becomes "When a builder reports a Dead End or proof that it cannot be done".
14. The `## Needs human` record has the form of `01-a-build-that-solves-problems.spec.md`, with a heading `### Q<k> · <entry id> · <title> · <kind>`, `k` counting from 1 in the order written. A record is never removed. An answered record gains `- **Answer:** <the user's answer, word for word>`.
15. Step 1.4, for the main agent: "While the Execution Agent runs, keep `tools/run-questions wait <id> --after <k>` running in the background, with `k` the highest record number shown so far. When it ends, show the new records to the user right away, start it again, and pass each answer to the Execution Agent with SendMessage. If the Execution Agent has ended, resume it with the answers."

### `tools/run-questions`

16. A Python 3 command with the standard library only, in the style of `tools/show-plan`, run from the project root. It only reads.
17. `tools/run-questions check <plan id> --after <k>` prints every record `### Q<j>` with `j > k` and no `Answer` line, in order, and exits `0`; with none, it prints nothing and exits `1`.
18. `tools/run-questions wait <plan id> --after <k>` checks every 10 seconds and ends like `check` as soon as there is one. It exits `3` with no output once the queue file has no entry `pending`, `running` or `needs-human`.
19. A missing queue file, or a missing or bad argument, exits `2` with one line on stderr.

### Guides

20. `docs/when-it-asks-you.md`: the row "The fix attempts for one verification ran out (3 by default)" becomes "A part is at a dead end, or there is proof it can't be done"; the paragraph "you get all open questions in one message once nothing else can move" becomes "you see each question as soon as it comes up, while the rest keeps building"; "What you are shown" matches the record form of rule 14.
21. `docs/execution-settings.md` and `docs/judge-decision.md` lose `Fix attempts`; `docs/judge-decision.md`'s sentence about "a fixed number of fix attempts (3 by default)" says that fixes have no limit, each failed one is undone and taken over by a fresh builder, and a Task asks only at a dead end.
22. `docs/images/build.py` `run()` and `answers()` lose "Out of fix attempts" and "with fresh fix attempts", saying "At a dead end: asks you" and "A fresh Sub-agent continues, with what was tried"; `docs/images/run.svg` and `docs/images/answers.svg` are redrawn with it, with no label overlapping.

## Examples

| Situation | Result |
|---|---|
| `grep -rniE "fix attempts|counts as one fix attempt|uses one fix attempt|attempts run out|new set of fix attempts"` over `skills/cross-execute/`, `agents/`, `docs/` (without `docs/adr/`) and `README.md` | no hit |
| Practice run 1: the test brief tells the first builder to base its fixes on "prices are rounded too early", and the second to base one fix on "the tax is added twice" | Fixes 1 and 2 are undone, each followed by a fresh builder; the third builder's first Tried line is `assumption tested: prices are rounded too early · wrong`; fix 3 is undone; fix 4 passes; no `needs-human` |
| Practice run 2: Task A needs live exchange rates with network calls forbidden; Task B is independent | Task A replans, then reports `can't be done` with the refused call; the main agent's chat shows `Q1` before Task B's PR opens; after the scripted answer "use a fixed rate of 1.1", a fresh builder's transcript opens with the record, the answer and every Tried line |
| `tools/run-questions check 7 --after 1` with records Q1 (answered) and Q2 | prints Q2, exits 0 |
| `tools/run-questions check 7 --after 2` | prints nothing, exits 1 |
| `tools/run-questions wait 7 --after 2` with every entry `done` | exits 3 |

## Not shown in the demo

- How long a stuck part runs before it reaches a dead end. There is no limit.
- Whether SendMessage reaches a running Execution Agent between its tool calls. Plan 38 relies on the same; practice run 2 proves it, and if it does not, the answer waits until the Execution Agent ends and is resumed, as today.
