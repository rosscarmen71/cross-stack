# Fixtures of plan 35 (Tests one Task at a time)

* `baseline/`: every file in plan 35's file scopes as committed at `58943c3`, before the build. Must-have 6 and the
  hook's "every answer exactly as today" guard compare with it.
* `hook/<layout>/`: a sample `verification-layer-paths.txt` and a Task's file list (`file-list.txt`), as the spec
  `task-1-demos/01-the-place-and-the-hook.spec.md` names them ("Sample calls").
* `projects/<name>/`: the four sample projects of Task 35.1's Other Specs, each with `expected.json` (the Builder
  Tests place the spec's table gives, and which file must hold the two lines). `expected.json` is not part of the
  project: `practice_run.py place` copies the project without it,
  and copies `package.json.fixture` as `package.json` (this repo holds no package file, plan 3's guard).
* `practice/`: the throwaway projects of the three practice runs and the two samples of Task 35.2 (`conflict`,
  `baseline`), built into git repos by `python3 -m test.plan_35.practice_run prepare <name>`.
