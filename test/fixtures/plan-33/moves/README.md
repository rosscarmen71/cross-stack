# Sample moves for check-move (plan 33, Task 33.1)

A small booking project, filed by plan, and its move into one set. A Check builds each sample as a scratch git
repo with `make_sample` in `test/plan_33/__init__.py`, so nothing binary is committed:

1. `before/` (or, for a sample with a `BASE` file saying `after`, the moved project: `before/` with its
   `test/` replaced by `after/`), plus the sample's own
   `before/` overlay if it has one, is committed on `main`. That commit is `--before`.
2. Branch `move`: `test/` is replaced by `after/test/`, the rest of `after/` is laid over the project, then the
   sample's `after/` overlay, then every path in the sample's `DELETE` file is removed. That is committed.
3. `@BEFORE@` in any file becomes the short `--before` commit, and `@CHECKER@` the path of
   `check-coverage-maps`.

`check-move test --before <commit> --table plan/plan-9/sorting.md` then runs from the sample's root
(`--plan 4 --table plan/plan-4/sorting.md` for `late-plan`). Every sample but `clean` breaks exactly one thing,
which its own README names. `clean` has one Check on each leaf the move uses: 6 moved, 2 sorted in, 1 moved not run,
1 repaired, 1 last result, 1 removed.
