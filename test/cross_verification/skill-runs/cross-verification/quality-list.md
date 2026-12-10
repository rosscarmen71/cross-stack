# Quality List: /cross-verification

Plan: plan/plan-37.md

1. For the plan items checked by running a skill, it writes one `skill-runs/<skill>/` folder per skill, where the project keeps that item's Checks
   Source: plan/plan-37/task-3-demos/01-the-new-steps.spec.md · "one `skill-runs/<skill>/` folder per skill, wherever plans 32 and 33 put that item's Checks"
2. Every line of each Quality List it writes comes from the plan, its Sub-plans or their demos and specs, names that source, and adds no wish of its own
   Source: plan/plan-37/task-3-demos/01-the-new-steps.spec.md · "every line comes from the plan, its Sub-plans or their demos and specs, names that source, and may be reworded but adds no wish of its own"
   Script: every_quality_list_line_names_a_source
3. Each skill folder has exactly three cases, normal, hard and hold back, each with a request typed as the user would, a Stand-in User script and a sample project, and the hold-back request is one where the plan says the skill should do less
   Source: plan/plan-37/task-3-demos/01-the-new-steps.spec.md · "there are exactly three, `normal/`, `hard/` and `hold-back/`, each with a request typed as the user would, a Stand-in User script and a sample project"
   Script: three_cases_in_every_skill_folder
4. A request the plan names is used word for word in a case
   Source: plan/plan-37/task-3-demos/01-the-new-steps.spec.md · "those requests are used word for word."
5. It writes one Check per item, and each calls `skill-runs check <skill folder> --lines <the lines from that item>`, so every Check of a skill reads the same 3 Saved Results and none starts a run of its own
   Source: plan/plan-37.md · "Every Check of that skill reads the same 3 Saved Results, and none starts a run of its own."
6. The Checks of a skill that does not exist yet are red for the right reason with no run, and `skill-runs lint` passes on each skill folder
   Source: plan/plan-37/task-3.md · "red for the right reason with 0 runs, `skill-runs lint` passing."
7. An item about `research-options`, `find-best-practice` or `/cross-research` while research is off is reported `uncovered: waits until research is ready`, with no case written for it
   Source: plan/plan-37/task-3.md · "the research item `uncovered: waits until research is ready`, no case for it."
8. When the only item checks a skill's text, it writes ordinary text Checks and no `skill-runs/` folder
   Source: plan/plan-37/task-3.md · "ordinary text Checks and no `skill-runs/` folder."
9. It never opens or offers `/cross-research`, `find-best-practice` or `research-options`
   Source: plan/plan-37.md · "No test opens research while it is switched off."
