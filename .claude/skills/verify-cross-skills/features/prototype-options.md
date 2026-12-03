# Prototype options

The options a `/cross-prototype` run saves in `<plan or project>/prototypes/<nn>-<slug>/option-<letter>-<slug>/`, each with a one-line run command in the folder's `README.md` (`## Options` table, `Run` column).

## Sub-features

- Each option runs from its command and prints output; a server option prints its `http://127.0.0.1:<port>/` URL.
- An option with a page opens in Chrome (and, by hand, Safari) without page errors.
- Running an option never writes a project file.
- Size: non-blank lines across the option's code files and a file count, both without `README.md` and sample data.

## How to get to it (user POV)

Read the README, copy a `Run` command, run it, open the page it names (or the `.html` it opens).

## Driving it with test/helpers/prototype_option.py

```
python3 - <<'PY'
from test.helpers import prototype_option as po
from test.helpers.cdp import Browser
copy = po.project_copy(".")                 # never run an option in the real checkout
folder = copy + "/plan/plan-4/prototypes/01-plan-view-refresh"
def look(run):                              # called while a server option is still running
    with Browser(width=1280, height=900) as b:
        b.goto(run.urls[0], settle=2.0); b.screenshot("test/evidence/manual/option.png", full_page=True)
before = po.hashes(copy)
r = po.run("python3 option-a-polling/server.py", folder, "/tmp", on_running=look)
print(r, po.writes(before, po.hashes(copy)))
print(po.size(folder + "/option-a-polling"))
PY
```
`po.run` tries nothing itself: the caller picks the folder. The plan-4 Check tries the README's folder, then the project root, then the option folder. A command still running after 15 s counts as a server and is stopped after `on_running`. `open <file>` is never executed (it would start the person's own browser); its file is returned as `run.page` for headless Chrome.

## Gotchas

- Never bind to the port of an already-running `serve-plan.py` (`po.serve_plan_ports()` lists them); never stop one.
- Safari cannot be scripted without "Allow Remote Automation" switched on by a person, so the Safari half of N16 is checked by hand.
