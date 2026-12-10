---
name: verify-cross-skills
description: Drive the Cross Skills repo's user-facing surfaces the way a user sees them - the Plan View (skills/cross-plan/tools/serve-plan.py + plan-view.html in a browser) and the docs diagrams (docs/images/*.svg) - with headless Chrome, and capture screenshots and DOM probes as Evidence. Use when a Check or a reviewer must prove what a plan or a docs page looks like, not just what its files say.
---

# Verify Cross Skills

This repo is a set of skills (Markdown) plus two things a person looks at: the **Plan View** (a plan file rendered in a browser, refreshing as it changes) and the **docs diagrams** (SVGs drawn by `docs/images/build.py`). Skill text itself has no runtime: an agent reads it, so its proof is the text (the Checks listed in the Coverage Maps in `test/coverage/` assert it).

All commands run from the project root. Only Python 3 (standard library) and Google Chrome are needed.

## Launch

* Plan View server, on a throw-away copy of plans so nothing real is edited:
  ```
  python3 -c "from test.helpers.plan_view import scratch_project; print(scratch_project())"   # -> /tmp/.../cross-check-project-XXXX
  PYTHONUNBUFFERED=1 python3 skills/cross-plan/tools/serve-plan.py <that folder> --port 8765 &
  ```
  Ready when it prints `http://127.0.0.1:8765/plan-view.html` and `curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8765/plan-view.html` gives `200`.
  To look at the real plans read-only, pass the project root instead of the scratch folder; never edit a plan through the view.
* Browser: `test/helpers/cdp.py` starts its own headless Chrome with a temporary profile per run (`with Browser() as b:`). Set `CHROME_PATH` if Chrome is not in `/Applications`.
* Teardown: stop the server you started (`kill <its pid>`); the `Browser` context closes its own Chrome and profile.

## Doctor

```
python3 -c "from test.helpers.cdp import find_chrome; print(find_chrome())"
python3 -c "import http.client as h; c=h.HTTPConnection('127.0.0.1',8765,timeout=3); c.request('GET','/plan-view.html'); r=c.getresponse(); print(r.status, len(r.read()))"
```
Chrome found, and `200` with a non-empty body, means the instance is worth driving. A different status means the port is owned by something else: pick another port, never kill what you did not start.

## Drive

```
python3 - <<'PY'
from test.helpers.cdp import Browser
with Browser() as b:
    b.goto("http://127.0.0.1:8765/plan-view.html?plan=plan/plan-9.md", settle=2.5)
    print(b.eval("Array.from(document.querySelectorAll('h1,h2,h3')).map(e=>e.textContent)"))
    b.screenshot("test/evidence/manual/plan-view.png", full_page=True)
PY
```
`b.goto(url)`, `b.eval(js)` (returns JSON values), `b.text()` (visible text), `b.scroll_to(js_expr)`, `b.screenshot(file, full_page=)`. Stable handles: the `?plan=` URL parameter, plain HTML elements (`h1`-`h3`, `table`, `iframe`, `img`, `video`, `blockquote`), visible text. Feature recipes are in `features/`.

## Layer View

The page of a project's tests is a file, not a server. Build it from a scratch copy, never from a folder whose Run Record you care about:
```
python3 skills/cross-verification/tools/show-layer <project> --no-open --out <scratch>/layer-view.html
```
It prints the headline and the page's path, and exits 2 with no layer, 3 when the tests are filed by plan. Open the path with `b.goto("file://<path>", settle=1)`. Stable handles: the `#layer-data` JSON block (every thing with its `sign`: `ok`, `bad`, `dk`, `eye`), the ids `tiles`, `probList`, `map`, `tbody`, `areaList`, `card`, `planSel`, `stale` and `notRun`, and the classes `sign <s>` and `word <s>` beside every sign. Open a part with `openArea('<area>')` or a click on its `tr.row`, a card with a click on an `.item`, and pick a plan by setting `planSel` and dispatching `change`. For the grayscale proof, screenshot with `document.body.style.filter='grayscale(1)'`. Opening the page must leave `git status --porcelain` and the Run Record's bytes as they were.

## Evidence

Evidence goes to `test/evidence/plan-<id>/<task-n or plan>/<check>/` (git-ignored): `log.txt` with what was probed, screenshots at each point of the matching demo, and the server output. Capture the action and the resulting state (for refresh: before and after the edit). Edit only scratch copies of plans, and confirm side effects (the plan file unchanged on disk) by reading the file, not by trusting the view.

## Cleanup

Stop the servers you started and delete the scratch project folders you created (`/tmp/.../cross-check-project-*`). Never delete `test/evidence/`.

## Helpers

* `test/helpers/cdp.py` - headless Chrome over the DevTools protocol (standard library only).
* `test/helpers/plan_view.py` - `scratch_project()` and `Server(root, port).start()/.stop()` for serve-plan.py.
* `test/helpers/svg.py` - reads a drawn diagram back into nodes and arrows (see `features/docs-diagrams.md`).
* `test/helpers/research_report.py` - reads a `/cross-research` report back into parts, sections, Findings and sources, and renders it as HTML for screenshots; `python3 -m test.cross_research.plan_5_research_run` makes real reports (see `features/research-reports.md`).
* `test/helpers/tree_demo.py` - opens a Decision Tree demo from disk at 1280px, walks it by its answer buttons and reads what it shows (see `features/tree-demos.md`).
* Whole layer: `python3 -m unittest discover -s test -t . && skills/cross-verification/tools/check-coverage-maps test` (see `test/coverage/layer.md` and the Coverage Map of each Area in `test/coverage/`). The Builder Tests place, `builder-tests/` at the project root, is not part of the Verification Layer: builders write and run their Builder Tests there, and it holds no Check.
