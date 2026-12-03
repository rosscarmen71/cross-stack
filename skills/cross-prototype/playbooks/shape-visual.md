# Shape: Visual

## When To Use
Read by `cross-prototype-chef` for an option that has a page: a layout, an interaction, a view or anything the person should see. An option whose output is only text in the terminal uses `./shape-logic.md` instead.

## Rules
* **Every option runs.** It has code that runs and a one-line run command, such as `open option-a-grid/index.html` or `python3 option-b-sse/server.py`. An option where nothing runs is never reported.
* **What is decided is REAL.** The part the options compare or decide is real, working code. Parts already decided or unrelated may be DUMMY: placeholder text, fake data, a stubbed endpoint. Name every part REAL or DUMMY in the report and in the README's Options table.
* **Size limit (hard).** At most 600 non-blank code lines and at most 5 files per option, unless the person asked for more in this run. Count across the option's code files, excluding `README.md` and sample data. Report the size after every build and revision.
* **Only installed tools and CDN scripts.** Vanilla HTML, CSS and JS, scripts loaded from a CDN, and the `python3` standard library. A new package, API key or external service is named in the PROPOSE report, and installed only into the scratch folder after the person's yes.
* **Read, never write, the project.** An option may read real project files or import real code. It never writes to them. It works on a copy in the scratch folder when it must change one.

## Steps
1. **One folder per option**, `option-<letter>-<slug>/`, in the scratch folder.
2. **One page per option**, or one page with a variant switcher (buttons or a keypress, each variant labelled) when the options differ only on the page. Each option still keeps its own folder and run command.
3. **Open without a build step.** Each page opens as a local file, or through a standard-library `python3` server (`python3 -m http.server <port>`, or the option's own `http.server` script) on its own free port. It works in current Chrome and current Safari on macOS: no browser-only APIs, no build tools.
4. **A log as well**, when there is behaviour behind the page (a server, a timer, a data flow): the option prints what happens to the terminal, so its output can be pasted.
5. **Run each option**: open its page or start its server, check that the page shows the decided part working, and give the report the page's path or URL and a short excerpt of the log.
