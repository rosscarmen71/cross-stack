# Sub-plan: Repairs that keep what you approved

**plan-id:** 42  ·  **task-id:** 42.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 42.1

**After this you can:** build a sample calendar plan and see a repair add a file the plan didn't list and name it in the PR, wait for a Task that is changing another file, keep the week starting on Monday, and keep an older behavior instead of stopping.
**Worth attacking:** whether two running Tasks can ever end up editing one file, and whether `needs-files` can be used to reach a file the plan forbids; both are rules later plans rely on.

## Goal
When the design as written doesn't work, a builder repairs it without trading away anything fixed: it may change files the plan didn't list by reporting `needs-files`, which the Execution Agent answers so that no two running Tasks hold one file, and it keeps both sides of a clash with older behavior when it can. It asks only at a Dead End, naming what is fixed.

## Why
- **Why the user wants this:** the user plans and designs so much up front so that, once a run is going, it can mostly work things out by itself ([What do deep modules mean here?](https://github.com/rosscarmen71/cross-stack/issues/38)).
- **Why this result:** "it can't just decide it's gonna start on Sunday instead"; "plenty of things I don't notice are still extremely important" ([Grill: Which steps follow deep modules, and which less is more?](https://github.com/rosscarmen71/cross-stack/issues/62), decision record 0040). The file list is not a specification because the user does not choose it, while what the plan puts out of scope or forbids is. A clash with older behavior is settled by keeping both when possible, and the plan is not finished until the user answers ([How are Checks organised over time?](https://github.com/rosscarmen71/cross-stack/issues/41)).
- **Why this approach:** the Execution Agent is already the only writer of file lists and the only agent that sees every Task, so it is the one that can keep two Tasks off one file. The hook already reads the list on every call, so it needs no change.

## Out of scope
- Everything outside this Task's file scope in the plan's Road Map.
- Choices the plan left open and `Mode` (42.3). This Task names `Major Change` only where 42.3's rule is pointed to.
- A file held by another plan: plan 31's rule, unchanged.
- Any change to `agents/hooks/guard-verification-layer.py`.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
Rules 13, 17 to 23 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md` and every path of `plan/plan-42/task-2-demos/01-a-repair-needs-a-file.html` hold in `task-decompose.md`, `handle-task.md`, `handle-verification.md`, `/cross-execute`, `cross-execute-sub-chef` and the guides.

### Final Verification
- `plan/plan-42/task-2-demos/01-a-repair-needs-a-file.html` (+ `.spec.md`): the seven answers to a `needs-files` report. Made with the decision-tree playbook. Each path is a requirement.
- Paths 1, 2 of `plan/plan-42/demos/02-when-something-is-in-the-way.html` hold.
- Slides 3, 4 and 5 of `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html` describe the result.
- Must-haves 5 and 6 of the plan, in practice run 3.
- `agents/hooks/guard-verification-layer.py` is byte-identical before and after this Task.
- Lines no rule here touches stay word for word.

## Current Delta
- `task-decompose.md` L9: a `How` that can't be followed as written is `needs-human`.
- `handle-task.md` L14–16: a file outside the file scope is `needs-human` "whatever the Run Settings say"; L63: "A Check contradicts the plan: stop and report `needs-human`".
- `SKILL.md` L25 (non-negotiable 4), L108 (same-file rule only at queue time), L145 (file lists written only when an entry starts), and step 3.2 has no answer to a request for files. Plan 31 adds the other-plan case to step 3.2.
- `handle-verification.md` L50: a Check that contradicts the plan is `needs-human` at once.
- `agents/cross-execute-sub-chef/AGENT.md` L20: "report `needs-human` if the work cannot go on".
- `docs/when-it-asks-you.md` L22 and `docs/execution-settings.md` L17: a file outside the list always stops for the user.

## How
- **`task-decompose.md` step 1:** "If the `How` cannot be followed as written … stop and report `needs-human`: the run never changes the plan." becomes "If the `How` cannot be followed as written, repair the design: keep everything fixed (`./handle-task.md`, "Repairs"), add the repair as items, and say so in your report. Report `needs-human` only at a Dead End. The run never changes the plan. If the work is far larger than the Sub-plan describes, report `needs-human`. (`principle-shaping-or-settled-work`)"
- **`handle-task.md`, Rules For The Execution Sub-agent:** the third paragraph of "Stay inside your worktree and your Task" becomes "When a repair needs a file outside your file list, stop that item and report `needs-files` (step 5.4) with each file and one line why; you are resumed once the Execution Agent answers. Never edit around the hook. Work that would break a line of `Permissions` or `out of scope` is never done: find another way, and report `needs-human` only at a Dead End." A new bullet **Repairs** holds rules 13 and 17 of demo 01's spec in two sentences, and points to `/cross-execute` step 3.2 for files. (`principle-shaping-or-settled-work`)
- **`handle-task.md` step 4.5:** "A Check contradicts the plan: stop and report `needs-human`." becomes "A Check contradicts the plan: if the verdict says it is an `existing` or `guard` Check, treat it as a problem and look for a way that keeps both (rule 23); report `needs-human` of kind `older behavior` only with proof there is none. Otherwise stop and report `needs-human`."
- **`handle-task.md` step 5.4:** `Entries` allows `T<n>: needs-files`, and the report gains `- **Needs files:** <each file and why, only with needs-files>` and, in `Choices made`, each file added for it as `Also changed <file>, which the plan didn't list, because <why>`.
- **`handle-verification.md` step 4:** the same as step 4.5's change, for the final verification: the fix sub-agent of step 6 looks for a way to keep both first.
- **`/cross-execute` non-negotiable 4:** "Work that needs a file outside its file scope … is `needs-human`, never a reason to widen the scope." becomes "A repair that needs a file outside its file list asks the Execution Agent for it (step 3.2); work that would break a line of `Permissions` or `out of scope` is never done."
- **`/cross-execute` step 3.2:** a new item "**Handle `needs-files`**" with rule 20 of demo 01's spec, in its order, including writing `# added for a repair: <why>`, the dated line in `road map evolution` and resuming the same builder with SendMessage; rule 18 (later Tasks are told); and rule 23's "the ship entry waits for an `older behavior` answer". The "File lists" rule gains "A file list may grow during the entry, only as "Handle `needs-files`" says."
- **`agents/cross-execute-sub-chef/AGENT.md` L20:** "report `needs-human` if the work cannot go on" becomes "report `needs-files` for a file outside your list, or `needs-human` if the work cannot go on".
- **Guides:** `docs/when-it-asks-you.md` L22 becomes "The work needs a file another running Task is changing, and that Task waits for this one too · always", and gains "A clash with something that already worked, with no way to keep both · always"; `docs/execution-settings.md` L17's row says a file outside the list is added and named in the PR, unless the plan forbids it.
- **Proof:** text Checks for every changed line; practice run 3 of the plan.

### How out of scope
- A new status for an entry that waits for a file: it stays `running`, and `road map evolution` says what it waits for.

## Context
- [auto-yes] 🟡 (agreed, but unsure) Repairs beyond the hook's file list → `needs-files`, answered by the Execution Agent; the hook stays unchanged.
- [auto-yes] 🟡 (agreed, but unsure) A repair needs a file another Task of the plan is changing → the running one waits for it; a pending one waits for this one; a mutual wait is a question with a recommendation.
- [auto-yes] A clash with older behavior → keep both first; ask only with proof.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Other Specs
- In practice run 3, the test brief makes Task B hold `src/colors.js` long enough for Task C to ask for it while B is still running.
- A helper worktree of plan 40 needs no request of its own: it uses its builder's list.
