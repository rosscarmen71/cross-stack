---
name: cross-plan
description: Turn a request into an approved, verifiable plan. Grill the user on what they want, demo the final state, identify the delta, grill how, break the work into Tasks with their own demos, define the permissions, and get approval. Planning only.
disable-model-invocation: true
---

# Cross Plan

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

## Goal

Turn the user's request into a plan that an Execution Agent with no other context can carry out and verify. First define exactly `what` the user wants and show it as approved demos, then define `how` to close the gap between the current state of the project and that final state.

## Non-Negotiables

* **What before how.** Never decide `how` until `what` is defined, demoed and approved.
* **Always record why.** Store why the user wants this, why this result, and why this approach in the plan's `why` field. They guide later decisions and verification.
* **Prefer visual demos.** Strongly prefer visual demos. Only use a spec-only demo when every visual playbook is impractical.
* **Everything is verifiable.** Every requirement is backed by a demo, a rule or a spec that a Judge can check.
* **Modular `Tasks`.** Break the work into `Tasks` that can each be worked on and tested separately, with their own definition of done.
* **The user approves.** The user approves every demo, the `Task` breakdown, every `Task`, and the final plan. Ask the user whenever a decision about `what` or `how` needs to be made.
* **Running a skill.** "Run the `/<skill>` skill" means open its `SKILL.md` and follow it. The Skill tool cannot start it.
* **Never execute.** This skill ends at an approved plan. It never starts carrying the plan out.
* **No Run Settings in the plan.** How work is shipped (commits, branches, pushing, PRs) and how a run behaves in general (how often it retries, when it contacts the user, how it decides an open choice) are Run Settings. They belong to the Execution Agent and are set when the plan is executed (ADRs 0002 and 0004). If the user brings one up, tell them so and leave it out of the plan.
* **Read and announce every principle.** Before a step's work, read `skills/principle-<name>/SKILL.md` in full for every principle the step names, and print `📖 Applying principle-<name>` in chat for each one. Then do the step's work as the principle asks.
* **Show the extraction table.** After any user message with more than one point, show a table with one row per point and the plan field it went to (point → plan field). Write every point that fits no field to the plan's `context` section as a one-line, tagged entry (`- [tag] text`), and ask the user about every point that cannot be placed. No point is dropped silently. At any step, when the user agrees to something but says they are unsure about it, mark it `🟡 (agreed, but unsure)` everywhere the plan, a `Sub-plan` or a spec records it, and whenever you mention it in chat. Remove the mark only when the user says they are sure.
* **Explain with a visual.** Whenever the user asks you to explain, elaborate, give options or "get in the weeds", asks a direct question or says "I don't understand", apply `principle-clarify-first` and `principle-prefer-visual-explanation`: the reply has a visual whenever one can be made, plus text, and offers research only as `principle-clarify-first` says. Until `/cross-research` exists, research is a `general-purpose` sub-agent doing web research.

## Output

```
project_root_folder/plan/
├── plan-<id>.md                      ← the plan (from ./templates/plan.md)
└── plan-<id>/
    ├── demos/                        ← global demos
    │   ├── <nn>-<slug>.<ext>
    │   ├── sketch-<nn>-<slug>.html   ← a sketch of options from /grill-what, never in `final verification`
    │   └── <nn>-<slug>.spec.md
    ├── task-<n>.md                   ← one Sub-plan per Task (from ./templates/sub-plan.md)
    └── task-<n>-demos/               ← that Task's demos
```

`<nn>` is a two-digit number starting at `01`, counted separately in each demos folder.

## 0. Setup

Principles: `principle-clarify-first`, `principle-get-sharp`, `principle-prefer-visual-explanation`, `principle-work-like-a-professional`.

GOALS:
* Create a new plan file in the project and fill in the generic fields.

STEPS:
0. **Copy steps 0–6 of this skill into the to-do list tool** before doing anything else, and keep it updated as you go.
1. **Scan all plan files inside the current project's plan folder.** Create a unique numerical `id` that no other plan in the project has.
2. Create a plan file following the template at `./templates/plan.md` in the `plan` folder in the root directory of the current project (`project_root_folder/plan/plan-<id>.md`). **Ask the user where the file should be placed if you are unsure.**
3. Fill in the new plan's `id` field with the unique id.
4. **Ask the user for the title of the plan.** Fill in the `title` field of the plan file.
5. Fill in the `date` field of the new plan with the current date.
6. Fill in the `status` field of the new plan with `writing in progress`.
7. **Open the Plan View.** From the project root, run `python3 <skill-dir>/../../tools/show-plan <id>`, where `<skill-dir>` is this skill's folder. It opens one page with the plan, its demos, its sketches and its `Sub-plans` in a sidebar. The page updates by itself every 2 seconds, so run this once per plan, and again only if the user asks for the page. From then on, never open a plan, demo, sketch or `Sub-plan` in its own tab: save the file, and tell the user which sidebar entry to click. New entries are marked ●.
   * **Then ask about dropped plans.** From the project root, run `python3 <skill-dir>/../../tools/plan-waits reminders`. For every unfinished plan it says needs a dropped plan, ask the questions of "A needed plan was dropped" in `./plans-that-wait.md` before anything else. Its lines about queued plans are for `/cross-execute`; leave them.
8. **Show the extraction table for the request.** If the request has more than one point, show where each point will go (point → plan field), write the points that fit no field to `context`, and ask about every point that cannot be placed, as the Non-Negotiables say.

## 1. Define The `What`

Principles: `principle-get-specific`, `principle-get-sharp`, `principle-get-measurable`, `principle-clarify-first`, `principle-prefer-visual-explanation`, `principle-demonstrate-understanding`, `principle-exhaust-the-design-space`.

GOALS:
* Come to an agreed understanding with the user about exactly `what` the user wants to accomplish.
* Create detailed demos and specifications of what a final successful outcome for this request looks like. If these specifications are met and the behavior of the code base matches that of the demos, then the request has been fulfilled.
* Fill in the `goal`, `why` and `final state` fields of the plan created in step 0.

STEPS:

### 1.1. Get Specific

Principles: `principle-get-specific`, `principle-get-sharp`, `principle-get-measurable`, `principle-clarify-first`, `principle-prefer-visual-explanation`.

GOALS:
* Resolve a vague definition of `what` the user wants for the request.
* Fill in the `goal` field and the "why the user wants this" part of the `why` field of the plan created in step 0.
* Fill in the `context` section of the plan created in step 0 with every point the user made that fits no other field.
* Optional: Add any scope restrictions identified in this section to the `out of scope` field in the plan created in step 0.
* Optional: Add any explicit permissions, or restrictions of permissions, that the user mentions about how the code may be edited to the `permissions` field in the plan created in step 0.

STEPS:
0. **Read the notes in the `permissions`, `out of scope`, `goal` and `why` sections of the plan template.**
1. Copy any parts of the request that only discuss `how` into the `how` field of the plan created in step 0, each marked `(from initial request)`. They are used in step 3.
2. Input the rest of the request to the **`/grill-what`** skill.
3. Based on the output of `/grill-what`, fill in the `goal` field and the "why the user wants this" part of the `why` field of the plan created in step 0. Additionally, if the user **explicitly** mentioned anything that should go into the `permissions` or `out of scope` sections, add that information to those fields as well. Copy every item in the returned **How notes** into the `how` field, each marked `(from initial request)`.
4. **Keep what was accepted as given.** Write every item in the returned **Accepted as given** list into the plan field it belongs to, marked 🟡, so the plan shows each answer the user waved through with "ok", "fine" or "good enough" rather than made specific.
5. **Extract into `context`.** Go through the request and every answer the user gave, and show the extraction table: one row per point, with the plan field it went to in steps 1–3. Write every point that fits no other field to the `context` section of the plan created in step 0, as `- [tag] text`, where the tag is the part of the plan it could affect. Ask the user about every point that cannot be placed, and place it from their answer.

### 1.2. Create Global Demo

Principles: `principle-demonstrate-understanding`, `principle-exhaust-the-design-space`, `principle-prefer-visual-explanation`, `principle-ask-only-real-choices`.

GOALS:
* Create one or more demos that show the intended behavior of the code base once it is in the final state that meets the request.
* Create a spec file to go along with each demo, for any specifications that cannot be shown in the selected demo format.

STEPS:
0. **Show the demo menu first.** Before building any demo, show the user a menu of the good, clearly different demo ideas, 1 to 4, each with the demo playbook that would make it, and tell the user which it will start with (`principle-ask-only-real-choices`). With only one good idea, say so and ask whether the user agrees. Otherwise ask which other ideas they want too. Build the one it starts with in steps 1–3, then every other idea the user picked. After each approved demo, the 1.3 revision loop offers any new ideas and asks "another, or enough?".
1. **Demonstrate understanding.** Match the description of `what` needs to be done from `/grill-what` in step 1.1 to one or more demo playbooks, and open each one at `./playbooks-demos/<title>.md`, with the title in kebab case. **You should have a very strong preference for visual playbooks. Only select the `spec.md` playbook if all other playbooks are impractical.**
2. Copy the selected playbook's `Creation Steps` into the to-do list tool. Run each of those steps now to create the demo. Store global demos in `project_root_folder/plan/plan-<id>/demos/`, named as the playbook's `Output` section says.
3. Run the `Show User Steps` in the playbook to show the user the demo.

>**Note: it may make more sense to split the demo into several different types of demos, especially if the request has separate parts. Some parts may be best expressed in slides or images, while a new feature's behavior may be best shown with a video of what it should do when you interact with it.**

### 1.3. Revision Loop

Principles: `principle-demonstrate-understanding`, `principle-exhaust-the-design-space`, `principle-get-specific`, `principle-clarify-first`, `principle-ask-only-real-choices`.

GOALS:
* Revise the demos that represent the intended behavior after the request is met, until the user is satisfied with each.
* Fill in the "why this result" part of the `why` field of the plan created in step 0.
* Keep offering new demos until the user explicitly says "enough".
* Add every point the user makes that fits no other field to the `context` section of the plan created in step 0.
* Optional: Add any scope restrictions identified in this section to the `out of scope` field in the plan created in step 0.
* Optional: Add any explicit permissions, or restrictions of permissions, that the user mentions about how the code may be edited to the `permissions` field in the plan created in step 0.

STEPS:
1. Explicitly ask the user if they are satisfied with the demos from step 1.2, which are intended to show the final state when the request is satisfied.
2. If the user is satisfied, skip to step 1.4. **If the user is not satisfied, explicitly ask the user what they want changed about the demo. Explicitly ask the user what about the demo does not reflect the intended final state or functionality that should be present once the request is done.**
3. Sharpen the definition of the final state, and how the demo needs to change, by inputting the answers to the last 2 questions into the **`/grill-what`** skill. Add any reasons the user gives for the result they want to the "why this result" part of the `why` field.
4. Update the demo with the requested changes. Then show the updated demo to the user.
5. **Offer new demos.** Each time the user approves a demo, offer the good new demo ideas, 1 to 4, each with its playbook, that would show something the demos so far have not (`principle-ask-only-real-choices`). If there is none, say so: "I have no other demo that would show you something new." Then ask "another, or enough?", for example "Want another demo, or is that enough?". Build each new idea the user picks with steps 1–3 of 1.2, show it, and revise it with steps 1–4 above.
6. **Only "enough" ends the loop.** The demo loop ends only when the user explicitly says "enough" or an explicit equivalent, such as "no more demos". Approving one demo, "ok", "yeah" or "looks good" do not end it: answer with step 5.
7. **Recount the skill runs.** When a change here alters the `final verification` list, redo steps 5 and 6 of 1.4 so the `Skill Runs` part matches it.

Repeat steps 1–4 of 1.3 until the user says they are satisfied with the demo. Then move on to step 1.4.
Being satisfied with a demo is not the end of the loop: keep running step 5, and move on to step 1.4 only when the user explicitly says "enough", as step 6 says.

### 1.4. Build Out The Final Verification

Principles: `principle-get-measurable`, `principle-get-specific`, `principle-prefer-visual-verification`, `principle-test-behavior-not-implementation`.

GOALS:
* Create a robust, detailed `final verification` list that will be used to determine when the request is completed.
* Define explicit rules and the explicit, detailed functionality that must be met.
* Identify all explicit, detailed requirements for what must be done.
* Fill in the `final state` field and the `final verification` sub-field of the plan created in step 0.
* Complete the "why this result" part of the `why` field of the plan created in step 0.
* Optional: Add any scope restrictions identified in this section to the `out of scope` field in the plan created in step 0.
* Optional: Add any explicit permissions, or restrictions of permissions, that the user mentions about how the code may be edited to the `permissions` field in the plan created in step 0.
* All specifications and demos a Verification Handler needs to build a substantial Verification Layer for the plan are in the plan document, the demos, or other linked files.

STEPS:
0. **Review the notes in the `final state` field and the `final verification` sub-field of the plan template.**
1. Add the path to every demo finalized in step 1.3 to the `final verification` list in the plan created in step 0. With each path, include a 1 to 2 sentence description of what the demo shows and the name of the demo playbook that made it.
2. Add all rules and specifications known so far that must be met for the request to be completed to the `final verification` list.
3. Fill in the `final state` field of the plan created in step 0 with a description.
4. **Never add a sketch.** Sketches saved as `plan/plan-<id>/demos/sketch-<nn>-<slug>.html` show the options of one question; they are not demos of the final state. Never add one to the `final verification` list.
5. **Mark the skill runs.** End every `final verification` item that can only be checked by running a skill or agent with `(skill run: /<name>)`. An agent counts as a skill. An item that only checks a skill's text, such as a word, a line or a link, is not a skill run. While research is switched off, an item about how `/cross-research`, `find-best-practice` or `research-options` behaves ends with `(skill run: /<name>, waits until research is ready)` and adds 0 runs.
6. **Fill in `Skill Runs`.** Fill the plan's `Skill Runs` part with a table, as demo 03 shows, with one row per skill the marked items name, counted once per plan however many items name it. Each row gives the skill, its 3 requests (normal, hard, hold back), 3 runs before the build if the skill exists today (else 0), 3 runs after the build, 1 run per Non-negotiable its runs check, the total runs, and twice as many judge answers. Add a total row to the table, and under it the line "Each request that fails adds 5 runs once the skill is fixed. Results still current from an earlier build are reused and cost nothing." When no item is a skill run, fill the part with the word `none` instead of a table. Count runs and judge answers only, never minutes or money.

## 2. Identify The Delta

Principles: `principle-get-specific`, `principle-prefer-visual-explanation`, `principle-shaping-or-settled-work`.

GOALS:
* Fill in the `current delta` field of the plan created in step 0.
* Identify the difference between the behavior of the code base now and what it is intended to be once the plan is completed.
* Identify the difference in the code base between the current state and the state once the plan is completed.
* Identify what needs to happen to close the difference between the current state and the intended state.

STEPS:
0. **Study unfamiliar code first.** For code the change touches that you have not studied in this chat, open `../how/SKILL.md` and follow it on that code before reading on. Skip code you already know (`principle-shaping-or-settled-work`).
1. **Identify the behavioral difference.** Read the code base and identify the differences between the demos and defined final state, and the current behavior and state of the project.
2. **Pinpoint the differences.** Identify what in the existing code base needs to be added, changed or removed to close the delta between the current and intended final state.
3. Record your findings in the `current delta` field of the plan created in step 0. Then fill in `What Changes From Before`: every way the project will work differently from today, as today → after. Mark ⚠ and put first every change the user did not directly ask for. Where a Check already proves what the plan asks for, say that it is reused, not copied.
4. **Read the other unfinished plans.** Read every other plan in `plan/` whose status is not `done` or `discarded`: its `goal`, `final verification`, `how`, `What Changes From Before` and `road map`. When this plan and one of them cannot both be true once both are built, such as one showing 3 options and the other 5, or one deleting a file the other changes, ask the user which wins, with a recommendation and why. The plan that loses is corrected before this plan is approved. When the other plan loses, show its changed lines in the Plan View and add a dated line to its `road map evolution` saying what changed and why. A plan being built (as `./plans-that-wait.md` defines it) is never changed: if it loses, this plan lists it in `Depends-on Plans` and changes that part back itself. Plans that change the same files in ways that fit together raise no question. New words and decisions are compared by `domain-modeling`, not here.
5. **Write the `Depends-on Plans` list.** List every unfinished plan whose output this plan uses, and every plan the user names, each as `- plan <id> (<title>): <why it is needed>`, or write `- none`. Plans that only edit the same files never go on it. Then, from the project root, run `python3 <skill-dir>/../../tools/plan-waits check <id>`. If it reports a loop, draw the loop for the user and ask which plan gives way, with a recommendation, and change that plan so the loop is gone before this plan is approved. Approving the plan approves the list.

## 3. Scope The `How`

Principles: `principle-clarify-first`, `principle-get-specific`, `principle-get-measurable`, `principle-exhaust-the-design-space`, `principle-experience-first`, `principle-shaping-or-settled-work`.

GOALS:
* Fill in the `how` field and the "why this approach" part of the `why` field of the plan created in step 0.
* Create a clear definition of how the user wants to close the delta between the current state and the intended state. It should mainly consist of any specific requirements, directions or methods the user wants.
* Identify every non-negotiable for both `what` and `how`, as specific and measurable as the user will agree to.
* Optional: Add any scope restrictions identified in this section to the `out of scope` field in the plan created in step 0.
* Optional: Add any explicit permissions, or restrictions of permissions, that the user mentions about how the code may be edited to the `permissions` field in the plan created in step 0.

>**Note: to check a fact, or a choice the user would not notice, you may write throwaway code in the system's temp folder, never in the project, and delete it when the check is done. A choice the user would notice, shown by building versions, is a prototype and needs their yes.**

STEPS:

### 3.0. Design First?

Principles: `principle-shaping-or-settled-work`, `principle-ask-only-real-choices`.

GOALS:
* Every design choice that other parts depend on is settled by `/cross-design` before or during the `how`, and nothing a `/cross-design` session settled is asked again.

STEPS:
1. **A session already ran.** If a `/cross-design` session ran earlier in this chat, start `how` from its code-level sketch: copy each decision into the `how` field, marked `(from /cross-design)`, and never ask the user again about what it settled.
2. **A big design choice.** Otherwise, if a design choice is open with more than one really different way to arrange the pieces, and other parts will depend on it, offer a session in one line, for example: "There are really different ways to build sharing. Want to work out the design with /cross-design first?" On yes, open `../cross-design/SKILL.md` and follow it in this chat, then do step 1. On no, work the design out in 3.1.
3. **A small design choice.** If other parts depend on a choice but one way is clearly right, ask `/cross-design` yourself, as its `playbooks/when-an-agent-asks.md` says, and write the answer in the `how` field, marked `(decided with /cross-design)`.
4. With no design choice, such as a typo fix, skip this step and say nothing about design.

### 3.1. Grill The `How`

Principles: `principle-clarify-first`, `principle-exhaust-the-design-space`, `principle-experience-first`, `principle-prefer-visual-explanation`, `principle-shaping-or-settled-work`, `principle-ask-only-real-choices`.

GOALS:
* Fill in the `how` field and the "why this approach" part of the `why` field of the plan created in step 0.

STEPS:
0. **Review the notes in the `how` field of the plan template.**
1. **Determine `how` to close the delta.** Run the **`/grill-how`** skill, with **`domain-modeling`**, to get specifications for how the user wants to update the code base to reach the intended final result. Input all known information about `what` the plan must do, the current delta, and every `how` item marked `(from initial request)`. Add the output list of specs to the `how` list in the plan created in step 0, and the reasons the user gives to the "why this approach" part of the `why` field.
2. If the returned list has any **What changes**, go back to section 1 (Define The `What`) and apply them through `/grill-what` and the 1.3 revision loop. Then redo section 2 (Identify The Delta) for anything the change affects, before continuing.
3. **Every gap gets a decision.** Do not leave 3.1 while an item of `current delta` has no decision in `how`. Before moving on, show the user one table of every gap, its decision and who decided it (the user, or you), with your hard-to-undo picks first, marked ⚠ (`principle-ask-only-real-choices`). Change what the user objects to.

### 3.2. Interrogate For Non-Negotiables

Principles: `principle-get-specific`, `principle-get-measurable`.

GOALS:
* Every non-negotiable for `what` and `how` is found, made as specific and measurable as the user will agree to, and recorded in the plan created in step 0.
* No non-negotiable conflicts with a demo, spec or any other part of the plan.

STEPS:
1. Run the **`/grill-non-negotiables`** skill. Input the whole plan created in step 0 (`goal`, `why`, `final state`, `final verification`, `current delta` and `how`) and every demo.
2. From the returned list, add each `what` non-negotiable to the `final verification` list and each `how` non-negotiable to the `how` list in the plan created in step 0, each with its **Verify by**.
3. Add any substantive **Why** to the matching part of the `why` field.
4. Check the returned **Files updated**. If any demos were changed, make sure the `final verification` list still describes them correctly.
5. **Recount the skill runs.** Redo steps 5 and 6 of 1.4 for every item this step added or changed. Each Non-negotiable checked by a skill run adds 1 run to that skill.

## 4. Create The Roadmap

Principles: `principle-decompose-tasks`, `principle-demonstrate-understanding`, `principle-test-behavior-not-implementation`, `principle-shaping-or-settled-work`.

GOALS:
* Break the plan down into modular `Tasks` that can each be worked on and tested separately.
* Create a `Sub-plan` file for every `Task`, with its own demos, `final verification` and task scope. A `Task`'s file scope is recorded only in the plan's `road map`.
* Identify which `Tasks` must run in sequence and which can run in parallel.
* Fill in the `road map` field of the plan created in step 0.
* Every item in the plan's `current delta` and `final verification` is covered by at least one `Task`.
* Optional: Add any scope restrictions identified in this section to the `out of scope` field in the plan created in step 0.
* Optional: Add any explicit permissions, or restrictions of permissions, that the user mentions about how the code may be edited to the `permissions` field in the plan created in step 0.

STEPS:

### 4.1. Break Down Into Tasks

Principles: `principle-decompose-tasks`, `principle-shaping-or-settled-work`.

GOALS:
* Propose a list of `Tasks` that together close the full `current delta` and meet the full `final verification`.

STEPS:
0. **Review the `goal`, `final state`, `final verification`, `current delta` and `how` fields of the plan created in step 0.**
1. Propose a list of `Tasks`. Give each one a title and a one-sentence goal. Every `Task` must follow these rules:
   * **Own Checks.** The `Task` has its own Checks. A `Task` may depend on the functionality of another `Task`, but if two `Tasks` would use the exact same Checks, merge them into one `Task`.
   * **Own demo.** The `Task` has at least one demo. If a visual demo is impractical, a spec file counts as the demo.
   * **File scope.** The `Task` lists the exact files it is allowed to create, change or delete. A `Task` that changes something other code uses (renaming, moving or changing a function, a file or a setting) also updates every place that uses it, and those places are part of its file scope.
   * **Task scope.** The `Task` states what is and is not included in it, and what it means for it to be done.
   * **Usable.** The `Task` is narrow but complete: it ends with something the user can use or see, written as one line, "After this you can …". One agent can finish it in one chat. The first `Task` is the smallest version that works, and bigger tidying the user agreed to is its own `Task`, first (`principle-shaping-or-settled-work`).
   * **Worth attacking.** When a `Task` had serious alternatives and its result is hard to change later, add one line saying so, as a hint for the build. Otherwise add none.
2. Give each `Task` an id of the form `<plan-id>.<n>` (for example `7.1`, `7.2`), numbered in the order the `Tasks` were created.

### 4.2. Identify Dependencies

Principles: `principle-decompose-tasks`.

GOALS:
* Know, for every `Task`, which other `Tasks` must finish before it can start.

STEPS:
1. For every pair of `Tasks`, mark them as **sequential** if their file scopes overlap, if one depends on the functionality the other adds, or if both add the same name, such as a route, a migration number or a setting key.
2. Mark every other pair as **parallel**. `Tasks` can only run in parallel if they change none of the same files, neither depends on the other's changes, and neither adds a name the other also adds.
3. Record each `Task`'s `depends-on` list (the ids of the `Tasks` it must wait for).

### 4.3. Approve The Breakdown

Principles: `principle-prefer-visual-explanation`, `principle-ask-only-real-choices`.

GOALS:
* The user approves the list of `Tasks` before any `Sub-plan` is written.

STEPS:
1. Show the user the `Task` list: for each one, its id, title, what they can do after it, what it waits for, and any Worth attacking line. Say that this is also the list of PRs to expect, plus one last PR for the whole plan. File scopes stay in the road map, for the agents.
2. **Explicitly ask the user if they approve the breakdown.** If not, ask what should change, update the `Task` list (repeating 4.1 and 4.2 as needed), and show it again. Repeat until the user approves.

### 4.4. Write The Sub-plans

Principles: `principle-demonstrate-understanding`, `principle-get-specific`, `principle-get-measurable`, `principle-test-behavior-not-implementation`, `principle-shaping-or-settled-work`.

GOALS:
* Every `Task` has a complete `Sub-plan` and demos that the user is satisfied with.
* Each `Sub-plan` stands on its own for an Execution Sub-agent and does not contradict the plan created in step 0.

STEPS:
>**Note: a big design choice that first turns up while writing a `Sub-plan` gets step 3.0 for that choice before the `Sub-plan` goes on.**

For each `Task`, in id order, write the `Sub-plan` yourself, with no helpers drafting it (`principle-use-helpers-on-purpose`):
1. Create the `Sub-plan` file following the template at `./templates/sub-plan.md` at `project_root_folder/plan/plan-<id>/task-<n>.md`. Set its `status` to `writing in progress`.
2. Fill in the `Sub-plan` fields from what is already known in the plan created in step 0:
   * `goal`, `out of scope`, `final state` and `final verification`: specific to this `Task`.
   * `why`: inherited from the plan, plus any reasons specific to this `Task`.
   * `current delta`: only the part of the plan's `current delta` that this `Task` closes.
   * `how`: only the plan's `how` items that apply to this `Task`.
   * `permissions`: inherited from the plan, unless this `Task` narrows them.
3. **Grill only the gaps.** Do not ask the user about anything already decided in steps 1–3. For decisions that are new to this `Task`, run **`/grill-what`** (for what the `Task` must do and show) and **`/grill-how`** (for how it should be done). Add the answers to the `Sub-plan`.
4. Create the `Task`'s demos by following steps 1.2 and 1.4 at the scope of this `Task`. Store them in `project_root_folder/plan/plan-<id>/task-<n>-demos/`, and add each demo's path, a 1 to 2 sentence description and the name of the demo playbook that made it to the `Sub-plan`'s `final verification` list.
5. Show the user the `Task`'s demos and run the 1.3 revision loop on them until the user says they are satisfied.
6. Set the `Sub-plan`'s `status` to `draft`.

### 4.5. Fill In The Road Map

Principles: `principle-decompose-tasks`.

GOALS:
* The `road map` field of the plan created in step 0 is a complete index of every `Task`.
* Nothing in the plan is left uncovered by the `Tasks`.

STEPS:
1. **Check coverage.** Confirm that every item in the plan's `current delta` and `final verification` is covered by at least one `Task`. Show the user anything uncovered, and add or update `Tasks` (back to 4.1) until everything is covered.
2. In the `road map` field of the plan created in step 0, add one row to the table for every `Task`: its id, title, what the user can do after it, `Sub-plan` path, file scope, `depends-on` and whether it can run in parallel.
3. Leave `road map evolution` empty. It is a log that the Execution Agent adds to if the road map changes during execution.

## 5. Define The Permissions

Principles: `principle-clarify-first`, `principle-get-specific`.

GOALS:
* Complete the `permissions` field of the plan created in step 0.
* Record the user's rules for the risky parts of this plan's work, such as a data migration, a destructive operation or a file many `Tasks` share.
* Do **not** ask about how a run behaves in general: how often it retries, when it contacts the user, how it decides an open choice, or what it does when something fails. Those belong to the Execution Agent (ADRs 0004 and 0006).
* Do **not** try to cover every possible situation. If step 5.1 finds no risk area, ask nothing.
* Optional: Add any scope restrictions identified in this section to the `out of scope` field in the plan created in step 0.

STEPS:

### 5.1. Find Risk Areas

Principles: `principle-clarify-first`.

GOALS:
* Know which parts of the plan are most likely to cause problems, so the right questions get asked.

STEPS:
0. **Review the notes in the `permissions` field of the plan template.**
1. Read the plan's `current delta`, the `road map`, every `Sub-plan`, and the code they touch. Identify risk areas. For example: files in many `Tasks`' file scopes, code with no tests, external services or APIs, data migrations, destructive operations, and `Tasks` with many dependents.
2. Turn each risk area into a question for step 5.2, with a suggested rule. For example: "`Task` 7.3 runs a data migration. Should the Execution Sub-agent always stop and ask before running it?" **Do not record the risks themselves in the plan.** They only shape the questions.

### 5.2. Interrogate For Rules

Principles: `principle-clarify-first`, `principle-get-specific`.

GOALS:
* Get the user's rule for each risk area from step 5.1.

STEPS:
1. Run the **`/grill-how`** skill. Input the risk-area questions from step 5.1, and all known context about `what` the plan must do and `how`. Ask only about what the plan's work may change, such as installing dependencies or deleting files. Never shipping, never how a run handles problems, and never what Claude Code's own settings control, such as network access or which commands may run.
2. If the user has no preference for a risk area, record nothing for it. Do not invent a rule.
3. Rules apply to the whole plan by default. Only create a rule for a single `Task` if the user explicitly asks for one.

### 5.3. Record The Permissions

Principles: `principle-get-sharp`.

GOALS:
* The `permissions` field is complete and readable by an Execution Sub-agent with no other context.

STEPS:
1. In the `permissions` field of the plan created in step 0, write one entry per rule from step 5.2, in the user's words.
2. Start any rule that applies to only one `Task` with that `Task`'s id, and add it to that `Task`'s `Sub-plan` as well. For example: `Task 7.2: always stop and ask before changing billing code.`

## 6. Finalize

Principles: `principle-get-sharp`, `principle-prefer-visual-explanation`, `principle-demonstrate-understanding`.

GOALS:
* Every field in the plan and in every `Sub-plan` is complete, consistent and answered.
* The user has reviewed the full plan, every `Sub-plan` and every demo.
* The user explicitly approves the plan.
* The plan and every `Sub-plan` have their `status` set to `approved`.
* Do **not** start executing the plan.

STEPS:

### 6.1. Sweep For Loose Ends

Principles: `principle-get-specific`, `principle-get-measurable`.

GOALS:
* No empty fields, placeholders, contradictions or unanswered decisions are left before the user reviews the plan.

STEPS:
1. Scan the plan created in step 0 and every `Sub-plan` for:
   * fields that are empty or still contain `<placeholder>` text,
   * `Sub-plans` that contradict the plan created in step 0,
   * decisions that were never answered.
2. Resolve each one with the user. Run **`/grill-what`** for anything about `what`, and **`/grill-how`** for anything about `how`. Update the affected files.
3. Set the `status` of the plan created in step 0 and of every `Sub-plan` to `draft`.

### 6.2. Review The Global Plan

Principles: `principle-prefer-visual-explanation`, `principle-demonstrate-understanding`.

GOALS:
* The user has reviewed and accepted the plan created in step 0 and its global demos.

STEPS:
1. Show the user the plan created in step 0, starting with `What Changes From Before`, its ⚠ items on top.
2. Show the user every global demo by running the `Show User Steps` in each demo's playbook.
3. **Explicitly ask the user if they want any changes.** If they do, follow step 6.4, then continue from here.

### 6.3. Review Each Task

Principles: `principle-demonstrate-understanding`.

GOALS:
* The user has reviewed and approved every `Task`.

STEPS:
For each `Task`, in id order:
1. Show the user the `Task`'s `Sub-plan`.
2. Show the user every demo for the `Task` by running the `Show User Steps` in each demo's playbook.
3. **Explicitly ask the user if they approve this `Task`.** If they want changes, follow step 6.4, then show the `Task` again. Move to the next `Task` only once the user approves this one.

### 6.4. Apply Changes

Principles: `principle-clarify-first`.

GOALS:
* Every change requested during review goes through the same questions and checks as the original.

STEPS:
1. Return to the step that owns the part being changed, and redo it for that change only:
   * a change to `what` (goal, final state, demos, final verification) → step 1,
   * a change to `how` → step 3,
   * a change to the `Task` breakdown → step 4.3, then the coverage check in step 4.5,
   * a change to a `Sub-plan` → step 4.4 for that `Task`,
   * a change to the `permissions` → step 5.
   * any change to the `final verification` also redoes steps 5 and 6 of 1.4, so the `Skill Runs` part is recounted.
2. Update every file affected by the change, then go back to the review step you came from.

### 6.5. Final Approval

Principles: `principle-prefer-visual-explanation`.

GOALS:
* The user has explicitly approved the whole plan, and the Execution Agent can start from it.

STEPS:
1. **Explicitly ask the user if they approve the whole plan.** If not, ask what should change and follow step 6.4.
   When `Skill Runs` is not `none`, the question names the total runs, the runs per skill, the judge answers, the 5 extra runs for each request that fails, and that the user reads every result before the build is done. For example: "Do you approve the whole plan? Before you do: testing it needs 13 skill runs (7 of /grill-what, 6 of /cross-plan) and 26 judge answers, plus 5 runs for each request that fails and is fixed. You will read every new result beside the judges' answers before the build is done." When it is `none`, the question says nothing about skill runs.
2. Once the user approves, set the `status` of the plan created in step 0 and of every `Sub-plan` to `approved`.
3. Tell the user the path to the plan, and that it is ready for `/cross-execute`. **Do not start executing the plan.**
4. **If the user drops the plan** instead of approving it, set its `status` to `discarded`, and ask the questions of "A needed plan was dropped" in `./plans-that-wait.md` about every unfinished plan that lists it.

## Principles

Read the leaf skill in full whenever you apply one. Each entry says when it applies. Print `📖 Applying principle-<name>` before the step's work.

* **`principle-work-like-a-professional`**: every step, read once at the start. Keep asking what a top professional, doing this exact thing, would do and ask here.
* **`principle-get-specific`**: steps 1, 1.1, 1.3, 1.4, 2, 3, 3.2, 4.4, 5, 5.2 and 6.1. Whenever the user states a want, a result or a rule with a vague word, push for the number, example or named thing behind it, and mark what the user accepts as given with 🟡.
* **`principle-get-sharp`**: steps 0, 1, 1.1, 5.3 and 6. When the user's wording is long, jumbled or muddled, offer precise rewordings and cut needless complexity, and keep the plan's own wording sharp.
* **`principle-get-measurable`**: steps 1, 1.1, 1.4, 3, 3.2, 4.4 and 6.1. Every want, rule and non-negotiable gets a way to check it, or is marked 🟡 as judged by eye.
* **`principle-clarify-first`**: steps 0, 1, 1.1, 1.3, 3, 3.1, 5, 5.1, 5.2 and 6.4, and at any step when the user asks to explain, elaborate, give options or "get in the weeds", asks a direct question or says "I don't understand". Ask the follow-up rather than guess, split broad questions, explain with a picture and ask again, and offer research only when outside facts would help or a recommendation is a guess; a bigger search runs only on the user's yes.
* **`principle-prefer-visual-explanation`**: steps 0, 1, 1.1, 1.2, 2, 3.1, 4.3, 6, 6.2 and 6.5, and at any step when the user asks to explain, elaborate, give options or "get in the weeds", asks a direct question or says "I don't understand". Explain, compare and show with a visual plus text whenever a visual can be made, starting with the Plan View opened in step 0.
* **`principle-demonstrate-understanding`**: steps 1, 1.2, 1.3, 4, 4.4, 6, 6.2 and 6.3. Show demos of the result, for the plan and for each `Task`, and get the user's feedback before anything is built.
* **`principle-exhaust-the-design-space`**: steps 1, 1.2, 1.3, 3 and 3.1. Offer the good, clearly different candidates side by side, as `principle-ask-only-real-choices` says: the demo menu, new demo ideas after an approved demo, and the options for `how`.
* **`principle-ask-only-real-choices`**: steps 1.2, 1.3, 3.0, 3.1 and 4.3, and at any step that gives the user multiple choice. Show only good, clearly different options, put to the user only the choices they would notice, and list the rest under **I decided these**, hard-to-undo picks first.
* **`principle-experience-first`**: steps 3 and 3.1. When a `how` choice trades the user's experience against implementation convenience, recommend the user's experience.
* **`principle-prefer-visual-verification`**: step 1.4. Write `final verification` items that drive the real surface the user sees, so a Judge can capture it.
* **`principle-test-behavior-not-implementation`**: steps 1.4, 4 and 4.4. Every `final verification` item, for the plan and for each `Task`, describes what the user can observe, not how the code does it.
* **`principle-decompose-tasks`**: steps 4, 4.1, 4.2 and 4.5. Break the plan into modular `Tasks` that verify on their own, and mark which run in sequence and which in parallel.
* **`principle-shaping-or-settled-work`**: steps 2, 3, 3.0, 3.1, 4, 4.1 and 4.4. Working out how to build it is Shaping Work: the better-organized way first and recommended, and the user chooses. Making the Tasks is Settled Work: tidying the user agreed to is a Task of its own, and goes first.
