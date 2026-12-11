### Bug fix

**You own this task. Plan, review, verify.** Do the investigation and the fix yourself, or hand a piece to a `cross-mode-chef` when that makes it clearly better [principle-use-helpers-on-purpose]. Pick each subagent's reasoning level and fast or standard speed for the job, per the Subagents section.

Be scientific. Every shipped line traces to runtime evidence. Belt-and-suspenders that "might help" is a hypothesis, not a fix. It does not ship. When evidence refutes a hypothesis, revert what it motivated. The smallest change the evidence justifies ships, nothing more.

1. Reproduce it yourself on the matching surface as `## Working Rules` says for proving UI or CLI work, even when a debug or instrumentation protocol says to ask the user to reproduce. Ask the user only with a stated, specific reason the control surface cannot reach the target, and only after driving it as far as it goes. If it won't reproduce directly, synthesize the trigger, tighten conditions, or instrument until it fires.
2. Binary-search the cause. Form the candidate hypotheses, then rule them out until one survives. Seed them with `how` over the affected subsystem and the related commits and PRs, read yourself with `git log`, `git blame` and `gh pr view`. Each pass, take the split that cuts the most remaining problem space, get runtime evidence, eliminate. When program state is unclear, add instrumentation or logging and read it as the code runs. Don't guess. Confirm the surviving *mechanism* with runtime evidence before step 3.
3. Plan the fix. If it crosses a function boundary and other parts depend on how it is arranged, follow `../../cross-design/playbooks/when-an-agent-asks.md` first. If the design caused the bug, the fix still stays small: say so, and offer a redesign, which starts only on a yes [principle-shaping-or-settled-work]. Make the fix yourself, or hand it to a `cross-mode-chef` on the `bug-fix` role's model with a specific scope.
4. Verify on the same surface. The original repro now passes. "Inconclusive" or wrong-surface is not a pass. Flag it. Unit tests show branch behavior, not bug absence.
5. If the fix didn't help, undo it. A fresh `cross-mode-chef` makes the next try, with the list of what was tried, and must try something different [principle-maker-never-has-the-last-word]. Two fixes that failed on one assumption: test the assumption before a third (`principle-attack-the-premise`). There is no limit on tries. Ask the user only at a real dead end, saying exactly why.
6. Stage the commits so the failing repro lands before the fix in git history. See the **tdd** skill for the failing-test-first cadence when the bug has a cheap local test path. Skip it when the test would be expensive, integration-heavy, or unclear. You may add tests. Never change or delete an existing one: `playbooks/broken-test.md` steps 3 and 4.
   This is the canonical **sequence-verifiable-units** principle skill, the failing test first and the fix on top.
7. Another bug found on the way: keep it out of this job. Once this PR is open, fix it next as its own job, with its own PR (`## Its Job PR`). Make no ticket.
8. Follow `playbooks/opening-a-pr.md`.

**Reply:** what was broken, root cause, fix, how you verified. Paste failing-then-passing repro output verbatim.
