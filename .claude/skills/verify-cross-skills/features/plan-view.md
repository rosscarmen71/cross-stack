# Plan View

A plan or Sub-plan file rendered GitHub-style in a browser, demos embedded, re-rendering within 2 s of a change.

## Sub-features

- Server prints `http://127.0.0.1:<port>/plan-view.html`; a second run on a served port prints the same URL and exits 0.
- `?plan=plan/plan-<id>.md` and `?plan=plan/plan-<id>/task-<n>.md` render; paths outside `plan/` get 404.
- Headings, lists, tables, blockquotes, inline code, links, `---`; `<placeholders>` grey italic.
- Linked `.html` demos in iframes with an "open" link; `.png/.gif/.svg` as images; `.webm` as video.
- Opened as `file://` it says a server is needed and how to start it.

## How to get to it (user POV)

`/cross-plan` step 0 runs `tools/show-plan <id>`, which starts the server and opens `/show-plan.html?plan=<id>`: a live sidebar with `plan-view.html` or a demo in a frame beside it (Checks: `test/test_show_plan.py`). By hand: run serve-plan.py with the project root and open the printed URL with `?plan=`.

## Driving it with test/helpers/cdp.py

Start `Server(scratch_project()).start()`, then `Browser().goto(base + "/plan-view.html?plan=plan/plan-9.md")`. Edit `<scratch>/plan/plan-9.md` and poll `b.text()` every 50 ms for the new text; `window.__marker` set before the edit and still present after proves no reload.

## Gotchas

- Chrome under Rosetta can take several seconds to start; `Browser` waits up to 60 s.
- Launch the server with `PYTHONUNBUFFERED=1` or its URL may sit in a pipe buffer.
- `serve-plan.py <root>` without `--port` uses its default port; if a server that is not serve-plan.py already holds that port, the printed URL is dead. Check with `lsof -nP -iTCP:<port> -sTCP:LISTEN` and never kill a server you did not start.
