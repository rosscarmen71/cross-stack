# Spec: Testing and writing skills

What Task 47.4 writes, and what a live run must show. Every behavior, rule and example is a requirement. "pstack" means pstack 0.15.36's poteto-mode.

## Behaviors

- **Given** this Task is built, **when** the scripted user asks "test whether this change to `/tidy-recipes` makes it better", **then** the chat writes a rubric of 3 to 6 criteria that no run sees, one organic request (and two more of plan 37's kinds, normal, hard and hold back), and runs each request on both versions through `skill-runs run` with `--as` set to a project-shaped name.
- **Given** those runs, **when** a path, file or prompt a version saw is searched, **then** none holds `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate` or `arena`.
- **Given** the results, **when** they are judged, **then** one fresh judge on a different model from the runs scores both sets in one pass on one scale, seeing labels like `A` and `B`, never a version or model name; the chat reads every result itself and says whether it agrees.
- **Given** the verdict, **when** the chat answers, **then** it gives the rubric table, per-version notes and a recommendation, says it changed nothing, and ends "Say 'keep it' and I'll make it a PR."; `git status` and the branches are as before.
- **Given** "write a skill that adds a recipe from a URL", **when** the chat finishes, **then** the skill has frontmatter `name` and `description`, every file it names exists, it was run on 3 requests through `skill-runs run`, and one Job PR holds it, with quotes from the runs in its Tests part.

## Rules

1. **`skills/cross-mode/SKILL.md`** gains two rows: "Does this change to a skill make it better? (test a skill, compare two versions)" → `playbooks/eval.md`, no change and no PR; "Write or change a skill" → `playbooks/authoring-a-skill.md`, one Job PR.
2. **`playbooks/eval.md`** is pstack's with these changes only:
   - The blind non-negotiables stay word for word.
   - step 2: "Per-candidate working dir with the variant in place." → "Each version runs through `../../cross-verification/tools/skill-runs run <skill folder> --case <case.md> --as <project-shaped name> --out <scratch folder>`, which gives it its own sealed test home with a Stand-in User. A version that lives in a project runs from a worktree of the project at that version."
   - step 4: "Spawn N parallel candidates on different models per the **arena** skill's Phase B. Each works in its own sanitized dir." → "Run N candidates in parallel with `skill-runs run --model`, on different models per the **arena** skill's Phase B. Each runs in its own sealed test home."; the subagent sentence → the adapter sentence of Task 47.1's rule 2.
   - step 5: "on a different model family" gains "(Opus, Sonnet and Haiku each count as different)" and "(principle-maker-never-has-the-last-word)".
   - step 6: "Read each candidate's local transcript under the active workspace's `agent-transcripts/` directory (the system prompt names this path). Do not glob across `~/.cursor/projects/*/`. That crosses workspace boundaries and reads private chats from unrelated projects." → "Read each candidate's transcript from its Saved Result in the scratch folder."
   - a new step 8: "Change nothing in the project. If the user says to keep the variant, run `playbooks/opening-a-pr.md` with it."
3. **`playbooks/authoring-a-skill.md`** is pstack's with these changes only:
   - step 1: "Use the **create-skill** skill (Cursor's built-in for authoring SKILL.md files)." → "Use `skill-creator`. In this stack, a new skill also gets a row in `rules/cross-doors.md` as a door (with `disable-model-invocation: true`) or a part, and the work-like-a-professional line in its first 15 lines; one adapted from pstack gets an `ADAPTED.md` row."
   - step 3: "Test cases if structural. Skip if subjective." → "Test cases if structural. If subjective, run it on 3 requests (a normal one, a hard one, one where it should hold back) through `playbooks/eval.md`'s step 2, and read every result."
   - step 4: "Run **Opening a PR**." → "Run `playbooks/opening-a-pr.md`."
4. **`skill-runs run`** gains four options, each optional, and does exactly what it did before when none is given:
   - `--case <path>`: the case is read from this file, in plan 37's `templates/skill-case.md` layout, instead of from the skill's verification home.
   - `--as <name>`: the two temporary folders are named `<name>` and `<name>-home` inside a fresh temporary parent; `<name>` must match `^[a-z][a-z0-9-]{1,30}$` and hold none of the blind words of rule 2, or the command exits 2.
   - `--out <folder>`: the Saved Result is written there, never into the verification home, and never reused.
   - `--model <opus|sonnet|haiku>`: `claude -p` runs on that model.
5. **`ADAPTED.md`** gains rows for both playbooks, with rules 2 and 3 summarised.
6. **Lines no rule here touches stay word for word.**

## Examples

| Input | Expected output |
|---|---|
| `skill-runs run skills/x --as eval-run …` | exit 2, "the name holds a word the skill must not see: eval" |
| `skill-runs run skills/x --kind normal` (no new option) | the same Saved Result and exit code as before this Task |
| a line-by-line comparison of each playbook with pstack's | differs only where rules 2 and 3 say |
| `git status --porcelain` after "test whether this change makes it better" | the same as before |

## Not shown in the demo

- How long each run takes; `skill-runs` waits for each to end as plan 37 says.
