### Bug fix

## When To Use
The Actionable Item corrects behavior that is wrong: something the Sub-plan says is broken, or a failure that a judge's verdict marked `problem`.

## Steps

**You own this task. Plan, review, verify.** Do the investigation and the fix yourself, or hand a big search to a lookup helper, as `handle-task.md` allows (`principle-use-helpers-on-purpose`). You never read the Checks, so work from the item or the judge's verdict.

Be scientific. Every shipped line traces to runtime evidence. Belt-and-suspenders that "might help" is a hypothesis, not a fix. It does not ship. When evidence refutes a hypothesis, revert what it motivated. The smallest change the evidence justifies ships, nothing more.

1. Reproduce it yourself on the matching surface by running the app or a throwaway script in your scratch folder, even when a debug or instrumentation protocol says to ask the user to reproduce. If you cannot reach the target at all, report `needs-human` with the specific reason, and only after driving it as far as it goes. If it won't reproduce directly, synthesize the trigger, tighten conditions, or instrument until it fires.
2. Binary-search the cause. In code you have not studied, run `how` on the affected subsystem before forming hypotheses. Form the candidate hypotheses, then rule them out until one survives. Seed them with a trace of the affected subsystem and the related commits and PRs for regression history, which you read yourself with read-only `git log`, `git blame` and `gh pr view`. Each pass, take the split that cuts the most remaining problem space, get runtime evidence, eliminate. When program state is unclear, add instrumentation or logging and read it as the code runs. Don't guess. Confirm the surviving *mechanism* with runtime evidence before step 3's design question. Before the fix, write down the cause you proved and the assumption it rests on: they are the `cause` and `assumption` of your Tried line. (`principle-fix-root-causes`)
3. Plan the fix. If the fix needs a design choice that other parts depend on, ask `/cross-design` as `feature.md` step 2 says. A bug the design caused still gets a small fix; say so in your report. Make the fix, inside the Task's file scope. Fix it everywhere the same fault appears: search your files for the same pattern. A place outside your files goes through `needs-files` (`./handle-task.md`).
4. Verify on the same surface. The original repro now passes. "Inconclusive" or wrong-surface is not a pass. Flag it. This is not proof: the next judge's verdict is.
5. Remove the temporary logging and throwaway scripts, then commit the fix. Write a failing Builder Test first where a cheap one exists, as `tdd` does (`../../tdd/SKILL.md`): before the fix of step 3, see it fail, and commit it before the fix. It never replaces a Check: never write, open or run a Check (ADR 0036).

**Report**, in the notes for `road map evolution` (`handle-task.md` step 5.4): what was broken, root cause, fix, how you checked it. Paste failing-then-passing repro output verbatim. Give the Tried line you added.