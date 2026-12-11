### Perf issue

**You own the measurement story. Plan, review, verify the numbers.** Tie every fix to a measurement, don't read source instead of measuring.

1. Capture a baseline trace as `## Working Rules` says. Vet the baseline, and each later number, with the **benchmark-checklist** skill.
2. `how` to ground hypotheses. Don't claim a perf ceiling without running it first.
   Try the performance mantras in order, cheapest first:
   1. Don't do it. Stop work whose result nothing uses rather than cheapening it.
   2. Do it, but don't do it again.
   3. Do it less.
   4. Do it later.
   5. Do it when they're not looking.
   6. Do it concurrently.
   7. Do it cheaper.

   When an earlier mantra meets the target, stop.
3. Plan the fix from the trace. If there is more than one sensible way to arrange the pieces and other parts depend on the choice, follow `../../cross-design/playbooks/when-an-agent-asks.md` with `Caller: /cross-mode` and the user's request as `Approved`; it runs `architect`. Make the change yourself, or hand it to a `cross-mode-chef` on the `perf-issue` role's model [principle-use-helpers-on-purpose]. Pick each subagent's reasoning level and fast or standard speed for the job, per the Subagents section. Review the diff. Capture a post-fix trace.
   Apply the **sequence-verifiable-units** principle skill, verifying each attempt before trying the next.
4. Parse and compare the artifacts (JSON to sqlite, diff). "Inconclusive" or wrong-surface is not a pass. Flag it.
5. Put the measurement in `## What you'll see`: one number before and after, with its unit, measured the same way.
6. Follow `playbooks/opening-a-pr.md`.

Sustained improvement of one number is a long job: `figure-it-out` until [Plan: /cross-mode: long jobs](https://github.com/rosscarmen71/cross-stack/issues/97) is built.

**Reply:** baseline number, post-fix number, delta, artifact path.
