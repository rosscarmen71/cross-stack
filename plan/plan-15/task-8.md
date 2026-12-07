# Sub-plan: Docs and the who-starts-whom diagram

**plan-id:** 15  ·  **task-id:** 15.8  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 15.1, 15.2, 15.3, 15.4, 15.5, 15.6, 15.7


## Goal
The docs and the one-page "who starts whom" diagram match the finished files, and the README says how to set up what lives outside the repo.

## Why
- **Why the user wants this:** Inherited from plan 15: it is unclear which agent does what and who starts whom.
- **Why this result:** Inherited from plan 15: the result includes a one-page "who starts whom" diagram.
- **Why this approach:** Inherited from plan 15. This Task runs last, so it describes files that exist.

## Out of scope
- Any change to how a skill, agent or hook behaves. If a file contradicts the plan, report it and do not draw around it.
- `docs/sub-agents.md` (15.1).
- Changing the user's own `~/.claude/`. The README tells the user what to do there.
- Decision records and catalogue rows that other plans left out of the README.

## Permissions
- Inherited from the plan.


## Final State
`docs/images/agents.svg` shows every skill and agent this plan changes and who may start whom, by depth. The agent tables list the three Helper types, the docs describe `Agents alive at once`, the estimate and the live page, and the README's Install section covers the update, the depth setting and the new links. ADRs 0018 and 0019 are accepted.

### Final Verification
- `plan/plan-15/task-8-demos/01-docs-and-diagram.slides.html` (+ `01-docs-and-diagram.spec.md`): today's `agents.svg` next to the proposed one, where each arrow comes from, and the changed tables, setup steps and lines. Playbook: `slides`.
- **The diagram matches the files, both ways** (rule 14). **Verify by:** list the arrows of `agents.svg` and the lines of the skills and agents in this plan's Road Map that say who may start whom; each has its match in the other list.
- **It can be read** (rule 14). **Verify by:** a screenshot at 900 pixels wide: no label leaves its box and no boxes overlap.
- **Only two pictures change.** **Verify by:** run `python3 docs/images/build.py`; it prints no `OVERFLOW`, and the Task's diff has no SVG but `agents.svg` and `asks-when.svg`.
- **The setup works from the README alone** (rules 1 and 3). **Verify by:** run its link commands with an empty home folder; every link opens a file, the three Helper agents and `standard-sub-agents` included. Read the update and setting steps against the plan's "Nesting Depth" item.
- **The docs describe the new setting and the estimate** (rules 4 and 7). **Verify by:** the spec's search for `Parallel entries`, and reading each line the demo lists.
- **One home for the numbers** (rule 15, NN i). **Verify by:** read the added lines; none states a number the spec's Rules forbid.
- **No behavior change** (rule 16, NN h). **Verify by:** the Task's diff has no file in `skills/` or `agents/`.
- **Every link works.** **Verify by:** open each relative link in the changed lines.



## Current Delta
- `docs/images/build.py`, `agents()`: draws the run and the Research Agent only, with no Helpers, depth or other skills.
- `README.md`, "Who does what", and `docs/architecture.md`, "The agents": no Helper rows, and picture descriptions that describe the old drawing.
- `README.md`, "Install": no update step, no depth setting, and no links for the three Helper types.
- `README.md` walk-through step 4, `docs/execution-settings.md`, `docs/when-it-asks-you.md` and `docs/workflow.md`: ask how many Tasks or entries may run at once. None mentions the estimate or the live page.
- `README.md` "Repo Layout", "Where to read more" and its decision records, `docs/README.md` and `docs/skill-catalogue.md`: lack the new agents, page, skill and ADRs.
- ADRs 0003 and 0005 say a judge or Verification Handler "does not count toward `Parallel entries`". ADRs 0018 and 0019 are `proposed`.
- ADR 0004 says Run Settings live "only in that Execution Agent", and does not know `run.json`.
- `docs/images/asks-when.svg` asks "How many Tasks at once?", `docs/plan-files.md` does not list `agents-live/`, and ADR 0008 says the brief has "exactly five items".
- ADR 0021 allows no edit to a pstack skill for how it starts agents.



## How
Plans 7, 9, 11, 14, 17 and 18 change some of these files first. Find each place by the quoted text. Where one of them reworded a line, make the same change to its new wording and keep what it added.

**The diagram**
1. Read the finished files first and list who may start whom. Demo slide 4 says where to look.
2. Replace `agents()` in `build.py` with the function below, and change it wherever that list differs. It has been run against today's `build.py`, together with the change to `asks_when()` below: no overflow, and no other SVG changes.
3. In `asks_when()`, "How many Tasks at once?" becomes "How many agents alive at once?", and "Start the run?" is added at the end of the same box.
4. Run `python3 docs/images/build.py` and look at both pictures. If plan 7 has not connected `/cross-research`, leave out the Research Agent under `/cross-execute`.

```python
def agents():
    d = Diagram("agents", cw=176, ch=52, nw=150, nh=42)
    for depth, says in enumerate(["your session", "depth 1", "depth 2", "depth 3", "depth 4"]):
        d.raw(f'<text x="{depth * d.cw + d.cw / 2}" y="-34" text-anchor="middle" font-size="{d.size}" '
              f'font-family="{FONT}" fill="#64748b" font-weight="600">{says}</text>', [(depth * d.cw, -46)])
    d.n("you", 0, 7, "you", "You")
    d.n("chat", 0, 8.6, "step", "Claude in your session")
    d.e("you", "chat", both=True)

    # /cross-execute
    d.n("ea", 1, 3.5, "step", "Execution Agent\ncoordinates the run")
    d.n("vh", 2, 0.5, "file", "Verification Handler\nbuilds the Checks")
    d.n("sub", 2, 4, "step", "Execution Sub-agent\nbuilds one Task")
    d.n("fj", 2, 7, "judge", "Judge\nfinal verification")
    d.n("fr", 2, 8, "step", "Research Agent\nfinds an outside fact")
    rows = [("vh", "file", "Helper\nwrites some Checks", "file", "Helper"),
            ("vh", "judge", "Judge\nreviews coverage", "judge", "Check helper"),
            ("sub", "judge", "Judge\nverifies the Task", "judge", "Check helper"),
            ("sub", "file", "Verification Handler\nchanges one Check", "judge", "Judge\nreviews the change"),
            ("sub", "step", "Helper\nbuilds some files", "step", "Helper"),
            ("sub", "muted", "Runner\none arena attempt", "step", "Helper"),
            ("sub", "step", "Execution Sub-agent\none Fix Attempt", "step", "Helper"),
            ("fj", "judge", "Check helper\nruns some Checks", "judge", "Check helper"),
            ("fr", "step", "Its own agents\nas in /cross-research", "step", "Helper")]
    for i, (by, kind, text, kind4, text4) in enumerate(rows):
        d.n(f"a{i}", 3, i, kind, text).n(f"b{i}", 4, i, kind4, text4)
        d.e(by, f"a{i}", route="auto" if by in ("fj", "fr") else "hvh").e(f"a{i}", f"b{i}")
    for k in ("vh", "sub", "fj", "fr"):
        d.e("ea", k, route="hvh")
    d.g(["ea", "vh", "a0", "b8"], "/cross-execute")

    # /cross-research
    d.n("ra", 1, 10.2, "step", "Research Agent\nanswers a Research Request", h=54)
    d.n("rs", 2, 9.7, "step", "Researcher\none per Output Type").n("lc", 2, 10.7, "judge", "Link Checker\nopens every link")
    for k, row in (("rs", 9.7), ("lc", 10.7)):
        d.n(k + "h", 3, row, "step", "Helper").n(k + "i", 4, row, "step", "Helper")
        d.e("ra", k, route="hvh").e(k, k + "h").e(k + "h", k + "i")
    d.g(["ra", "rs", "lci"], "/cross-research")

    # skills that run in your own session
    own = [("step", "One attempt\n/arena"), ("judge", "Cross-judge\n/arena"), ("step", "One adversary\n/interrogate"),
           ("step", "Reader per source\n/why"), ("step", "Synthesizer\n/why"), ("step", "Reader per feature\n/maintain-\nverification-skill"),
           ("step", "Helper per feature\n/create-\nverification-skill"), ("file", "Helper: some Checks\n/cross-verification"),
           ("judge", "Judge\n/cross-verification"), ("step", "Worker\n/swarm"), ("step", "Worker\n/poteto-mode"),
           ("step", "Reader of past chats\n/recall"), ("step", "Worker or judge\n/figure-it-out")]
    for i, (kind, text) in enumerate(own):
        tall = 54 if text.count("\n") == 2 else None
        row = 12.3 + i + 0.25 * max(0, min(i, 7) - 5)
        d.n(f"o{i}", 1, row, kind, text, h=tall)
        d.n(f"p{i}", 2, row, kind, "Check helper" if i == 8 else "Helper", h=tall)
        d.e("chat", f"o{i}", route="hvh").e(f"o{i}", f"p{i}")
    d.g(["o0", "p12"], "Skills that run in your own session")

    # nesting off
    d.n("off", 3, 14.7, "step", "Your session\nstarts them all")
    for i, (kind, text) in enumerate([("step", "Execution Agent"), ("file", "Verification Handler"),
                                      ("step", "Execution Sub-agent"), ("judge", "Fresh Judge")]):
        d.n(f"f{i}", 4, 13.2 + i, kind, text).e("off", f"f{i}", route="hvh")
    d.g(["off", "f0", "f3"], "When nesting is off (all at depth 1)")
    d.e("chat", "ea", route="hvh", both=True).e("chat", "ra", route="hvh", both=True)
    return d
```

**`README.md`**
- Walk-through, the step that starts "**`/cross-execute plan 7`** shows you the run's settings": the text on demo slide 8.
- "Who does what": the picture's description becomes "Who may start whom, by depth: the agents of a run, of /cross-research, and of the skills that run in your own session". Add the three rows of demo slide 5, each linked to its `AGENT.md` like the others, below the row of the agent that starts it. Add the slide's sentence under the table, before "These limits are enforced by a hook", with "Sub-agents" linked to `docs/sub-agents.md`.
- "These limits are enforced by a hook, … and not only by instructions." gains: "A Judge and its Helpers have no tools to edit files."
- "Repo Layout": the three Helper folders under `agents/`, each below its starter, `tools/` ("the live run page") under `cross-execute/`, and `standard-sub-agents/` ("when and how an agent starts others") under `skills/`.
- "Install": add the three names to the loop that starts `for a in cross-execute-chef`. Leave the loop that starts `for a in cross-research-chef` alone: plan 17 adds its agents there. Add the sentence about `standard-sub-agents` after the **Skills** loop, and "**Letting agents start agents**" (demo slide 7) after the links, before "The hook only works in Claude Code".
- "Status": in the line that starts "Claude Code does not apply a sub-agent's hook", the change on demo slide 9. If plan 17 removed the line, add nothing.
- "Where to read more": `sub-agents.md` in the folder list and in the table ("When does an agent start other agents?"), and rows 0018 and 0019 in number order in the decision records.

**The other docs**
- `docs/README.md`: "Sub-agents" under "How It Works", after "Architecture".
- `docs/architecture.md`: the three rows and the sentence of demo slide 6, the README's new picture description, and a row in "Going deeper": "When an agent starts others" → `sub-agents.md`.
- `docs/execution-settings.md`, `docs/when-it-asks-you.md` and `docs/workflow.md`: the lines on demo slide 8. In `when-it-asks-you.md`, the two messages go after the paragraph that starts "One case is reported but not asked".
- `docs/skill-catalogue.md`: the `standard-sub-agents` row at the end of the table under "**The cross skills** (mine)". Leave the pstack tables alone: plan 17 rewrites them.
- ADRs 0003, 0005, 0018 and 0019: the lines on demo slide 9, and nothing else in them.
- ADR 0004: one new line at the end of "Consequences", and nothing else: "- One exception: the main agent copies `Agents alive at once` into `plan/plan-<id>/agents-live/run.json`, so the live run page can show it. No agent reads its settings from there, and the next run overwrites it."
- `docs/plan-files.md`: in the tree, after `file-scopes/`, a line for `agents-live/`, "what each agent of the latest run is doing, for the live run page"; and "The queue file and `file-scopes/` are never committed." becomes "The queue file, `file-scopes/` and `agents-live/` are never committed."
- ADR 0008: one new line at the end of "Consequences", and nothing else: "- The brief opens with the five parts of the Sub-agent Standard (plan 15). The five items follow them, unchanged and in the same order."
- ADR 0021: one new line at the end of "Consequences", and nothing else: "- One exception: where a skill starts agents, it follows the Sub-agent Standard, even where its source does not. This covers `arena`, `interrogate`, `why`, `swarm`, `poteto-mode`, `recall`, `figure-it-out`, `create-verification-skill` and `maintain-verification-skill`. Taking in a newer version keeps these lines."

**Older Verification Layer tests**
- `test/plan_1/test_task_4_diagrams.py`, `test_agents_has_the_research_agent_beside_the_execution_agent`, will fail. It wants the Research Agent in the Execution Agent's row, with no arrow except to the main session. Rule 14 needs its arrows to the Researcher and the Link Checker. A Verification Handler must change it, never this Task.
- These must still pass, and the new drawing keeps the texts they look for: `test_agents_rendered_with_research_agent_and_no_overlaps` and `test_guard_build_py_regenerates_every_committed_svg_unchanged` in the same file, and the README, catalogue and architecture tests in `test/plan_1/test_task_3_docs.py`. That last file reads the first `for a in` loop, which this Task leaves alone.
- The guards that freeze docs and SVGs in `test/plan_1/` and `test/plan_2/` are skipped, because those plans are `done`. Checks that plans 7, 9, 14 and 17 add for these docs do not exist yet.

### How out of scope
- Rewriting or reordering text the demo does not list.
- A second diagram, or new shapes and colors in `build.py`.



## Context
None.



## Other Specs
- None.
