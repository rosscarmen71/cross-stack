## Skill Runs

Read from step 3 of `./from-scratch.md`, `./from-existing.md` or `./one-set.md`, for every `final verification` item that can only be checked by running a skill or agent. `/cross-plan` marks such an item `(skill run: /<name>)`. A skill gives a different result every time, so it is run on 3 requests, and every Check of that skill reads the same 3 Saved Results (ADR 0031). An item about a skill's text, not what the skill does, gets an ordinary Check and does not come here.

The tool is `../tools/skill-runs`. It runs the skill in a sealed test home with a Stand-in User, keeps each run as a Saved Result, runs the script checks, has two fresh judges answer every other line, and decides each line.

### 1. Group The Items By Skill

GOALS:
* Every item checked by running a skill belongs to exactly one skill.

STEPS:
1. List every such item with the skill or agent it runs. Group the items by skill.
2. **Research skills.** While research is switched off, an item about `/cross-research`, `find-best-practice`, `research-options` or `cross-research-chef` gets no case, no folder and no Check. Put it on the list as `uncovered: waits until research is ready`.
3. Make one folder for each skill except the research skills, `skill-runs/<skill>/`, wherever plans 32 and 33 put that item's Checks: their Area folder in a one-set project, or the plan's Checks folder, such as `test/plan_<id>/`, in a project filed by plan. The folder name is the skill's name without `/`.

The skill folder is part of the Verification Layer, so the builder never sees it. Its Saved Results, verdicts and Results Page are Evidence, in `<evidence folder>/skill-runs/<skill>/` of the project's main checkout, and are never committed.

### 2. Write The Quality List

GOALS:
* Every quality the plan asks of the skill is one line, and every line names where it comes from.

STEPS:
1. Write `<skill folder>/quality-list.md` in this form:

   ```md
   # Quality List: /<skill>

   Plan: plan/plan-<id>.md

   1. <one quality, worded clearly>
      Source: <path relative to the repo root> · "<words copied from that file>"
   ```

2. Take every line from the plan, its Sub-plans, or their demos and specs, and nowhere else. Word it more clearly if you need to, but add no wish of your own. One line holds one quality.
3. Each `Source:` names the file and copies the words the line comes from, word for word.
4. The skill and the Stand-in User never see this list. Never copy a line of it into a case or the sample project.

### 3. Write The 3 Cases

GOALS:
* The skill runs on exactly 3 requests that look real: normal, hard and hold back.

STEPS:
1. Write `normal/case.md`, `hard/case.md` and `hold-back/case.md` in the skill folder, each from `../templates/skill-case.md`.
   * **normal:** the plain request the plan is about.
   * **hard:** the same job made harder in a way the plan names, such as vague words, more parts or an edge case.
   * **hold back:** a request where the plan says the skill should do less: confirm, decline, or stop early.
2. When the plan names its own request for a kind, use it word for word.
3. Each request is typed as the user would type it, starting with `/<skill>` when they would. Nothing in the request, the Stand-in User's script or the sample project says it is a test.
4. The Stand-in User's script says who they are and what they answer to the questions the skill is likely to ask. Otherwise they accept the recommendation.
5. In all 3 cases, the sample project holds only the pieces the plan names, or the project itself at the commit being tested (`principle-shaping-or-settled-work`).

### 4. Write The Script Checks

GOALS:
* A script checks every line a script can check, and no judge is asked about it.

STEPS:
1. For each line a script can decide, such as "changes no file" or "names the three note kinds", write a function in `<skill folder>/script-checks.py`. It takes the Saved Result (`conversation`, `diff`, `run` and `folder`) and returns whether it passed and what it found.
2. Add `Script: <function name>` under that line's `Source:`.

### 5. Write One Check Per Item

GOALS:
* Each item has one Check, and every Check of a skill reads the same 3 Saved Results.

STEPS:
1. Write one Check per item, in the project's framework. It calls `skill-runs check <skill folder> --lines <n,…>` with the item's line numbers and writes the output to its Evidence location. The tool is `<path to cross-verification>/tools/skill-runs`. This Check is the item's `person` Check.
2. The Check passes on exit 0, fails on exit 1 with the tool's "expected …, found …" lines, and is `needs-human` on exit 3, as plan 34 defines them. A skill Check adds no new kind of Check status.
3. Every Check of the skill reads the same 3 Saved Results, and none starts a run of its own. The tool runs a request again only when something in its fingerprint changed, and Checks that start together wait for that one run.
4. Two judges on different models decide every line a script does not, each with a quote from the result as proof. A line they cannot settle is `needs-human`, for the user to decide (`principle-maker-never-has-the-last-word`).
5. Put each Check on the Check list of the playbook that sent you here, with its item, its Task, the kind `automated` and its Evidence location, and each research item as `uncovered`.

### 6. Lint

GOALS:
* Every line's source is real, and all 3 cases exist.

STEPS:
1. Run `<path to cross-verification>/tools/skill-runs lint <skill folder>`. Fix every problem it prints and run it again until it passes.

### 7. Red First

GOALS:
* Each skill Check fails now for the right reason, or the lines already true are known.

STEPS:
1. A skill that does not exist yet is red for the right reason, with no run. Its Checks fail with `FAIL /<name> does not exist yet`.
2. A skill that exists today runs its 3 requests before the build, with `SKILL_RUNS_STAGE=before-build` set when its Checks run, and the judges decide every line. Report each line that already passes as `already true` in the red-first result. Never change a line or a case to make it fail. A failure at this stage never starts the rule of 3 passes in a row.

### Breaking A Skill Non-negotiable

Read by the judge when it breaks a Non-negotiable on purpose (plan 34) that a skill run checks.

1. Change the skill's text in the throwaway copy, in the plainest way that should be caught.
2. Rerun only the one request that shows the break best: `<path to cross-verification>/tools/skill-runs check <skill folder> --lines <its line numbers> --break <name> --kind <kind>`. That is 1 run.
3. The tool saves that run under `<evidence folder>/breaks/<name>/`, never over the shared Saved Results, and keeps it out of the pass and fail history.

### After The Build

During a build, the judge's verdict lists every skill with new Saved Results under `Needs your eye`, with its Results Page. The user reads all 3 results beside both judges' answers before the plan is `done` (`principle-maker-never-has-the-last-word`). When they disagree, the Quality List line is corrected first from their words, then the same Saved Results are judged again (`/cross-execute` step 4).
