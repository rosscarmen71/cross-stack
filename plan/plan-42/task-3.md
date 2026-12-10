# Sub-plan: Choices a professional would make

**plan-id:** 42  ·  **task-id:** 42.3  ·  **Date:** 2026-12-09  ·  **Status:** approved

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 42.2

**After this you can:** run a sample plan with open choices in each Mode and see each picked with a reason, a Major one asked in Hands-on and shown first in Bad news in Hands-off, a delete asked in both, `/cross-design` asked about a design choice, and a saved prototype reused.
**Worth attacking:** whether "a top professional would pick" can be used to slip in work nobody asked for; the line between Major and not Major.

## Goal
Fold `Undecided choices` into `Mode`. Every open choice is decided as a top professional would, as long as it fits the plan, and listed with one line why; a `Major Change` is asked first in `Hands-on` and made and shown first in `Hands-off`; anything that can't be undone is asked in both. Work the request can't work without is kept. Design choices other parts depend on go to `/cross-design`, and saved prototypes are reused.

## Why
- **Why the user wants this:** they love how pstack "makes clean, minimal decisions" (goal 3).
- **Why this result:** a build does what the request needs to really work and only suggests extras ([Grill: Which steps work like a professional?](https://github.com/rosscarmen71/cross-stack/issues/69)); the plan's gaps are the agent's to decide and list ([What do deep modules mean here?](https://github.com/rosscarmen71/cross-stack/issues/38)); "Major" depends on "the significance of the decision" ([Grill: Which steps follow deep modules, and which less is more?](https://github.com/rosscarmen71/cross-stack/issues/62)); "if an agent is building stuff and it needs to make a decision about architecture or system design, etc. it should console [consult] the cross design skill" ([What does /cross-design give you?](https://github.com/rosscarmen71/cross-stack/issues/51)); a prototype's real parts may be reused, never its fake ones (decision record 0010).
- **Why this approach:** plan 38 left the merge of the two settings to this plan; the settled decisions leave `Undecided choices` nothing of its own.

## Out of scope
- Everything outside this Task's file scope in the plan's Road Map.
- `/cross-design`, `/cross-prototype` and `tools/show-prototype` themselves.
- Plan files already written, which keep their old template note.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.

## Final State
Rules 14 to 16 and 24 to 28 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md` and rules 1 to 16 of `plan/plan-42/task-3-demos/01-choices.spec.md` hold.

### Final Verification
- `plan/plan-42/task-3-demos/01-choices.spec.md`: the exact wording for the setting, the "Choices" rule, `task-decompose.md` step 5, `/cross-design`, saved prototypes, the plan template and the guides, and practice run 4. Made with the spec playbook. Each behavior, rule and example is a requirement.
- Paths 3 to 9 of `plan/plan-42/demos/02-when-something-is-in-the-way.html` hold.
- Slides 3 and 6 of `plan/plan-42/demos/01-a-build-that-solves-problems.slides.html` describe the result.
- Must-haves 7 and 8 of the plan, in practice run 4.
- No file in `skills/`, `agents/`, `docs/` (outside `docs/adr/`) or `README.md` names the setting `Undecided choices` (a case-sensitive search).
- Lines no rule here touches stay word for word.

## Current Delta
- `agents/cross-execute-chef/AGENT.md` L40: the `Undecided choices` row; after plan 38, the `Mode` row says nothing about a `Major Change`.
- `handle-task.md` L20 and L31; step 5.4's report has no `Major changes made`.
- `task-decompose.md` L25: an item in no row is dropped.
- `feature.md` L11 and L23, `bug-fix.md` L14, `refactoring.md` L14: `architect` directly; the undecided-choices rule.
- `prototype.md` L13 and L17: no look for a saved prototype; the old rule.
- `SKILL.md` L25 and L199; step 1.4 has nothing for an offer of `/cross-prototype`.
- `skills/cross-plan/templates/plan.md` L39: the permissions note names `Undecided choices`.
- `docs/execution-settings.md` L10 and L15–16, `docs/when-it-asks-you.md` L30 and L74.
- `docs/adr/0006-problem-handling-belongs-to-the-execution-agent.md` L7 has "Changed by" lines for 0033 and 0040, none for this.

## How
- Every rule of `plan/plan-42/task-3-demos/01-choices.spec.md`, word for word where it gives the words.
- The "Choices" bullet names `principle-work-like-a-professional`; `feature.md` step 2's new text names `principle-shaping-or-settled-work`.
- A `Major Change` is judged by the builder, guided by the glossary entry; the number of files does not decide it.
- The line in decision record 0006 follows its existing "Changed by" form.
- **Proof:** text Checks for every changed line and for the absence of `Undecided choices`; practice run 4 of the plan, once in each Mode.

### How out of scope
- A list of choices that count as Major.
- Any change to plan 38's `Mode` values or default.

## Context
- [auto-yes] `Undecided choices` merges into `Mode`; the setting is removed.
- [auto-yes] Asked in both Modes: anything that can't be undone, and a change to what was approved with no other way.
- [auto-yes] A `/cross-design` flag → another way first, then a question in either Mode.
- [auto-yes] 🟡 (agreed, but unsure) `/cross-prototype` is offered only in `Hands-on`, for a Major decision where seeing versions run would help.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.

## Other Specs
- In practice run 4, the sample project's "real database" is a SQLite file in the throwaway project; "unchanged" is a byte comparison.
- The `prototype/date-picker` branch of practice run 4 is made with `tools/show-prototype`'s own format by the test setup, not by a live `/cross-prototype` session.
