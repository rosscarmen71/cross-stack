# Shape: Logic

## When To Use
Read by `cross-prototype-chef` for an option whose question is code, an algorithm, a data flow or a back-end choice, and whose output is text in the terminal. An option with a page uses `./shape-visual.md` instead.

## Rules
* **Every option runs.** It has code that runs and a one-line run command, such as `python3 option-a-polling/run.py`. An option where nothing runs is never reported.
* **What is decided is REAL.** The part the options compare or decide is real, working code. Parts already decided or unrelated may be DUMMY: a stub, a hard-coded value, a fake. Name every part REAL or DUMMY in the report and in the README's Options table.
* **Size limit (hard).** At most 600 non-blank code lines and at most 5 files per option, unless the person asked for more in this run. Count across the option's code files, excluding `README.md` and sample data. Report the size after every build and revision.
* **Only installed tools.** The `python3` standard library first, or what is already installed. A new package is named in the PROPOSE report, and installed only into the scratch folder after the person's yes.
* **Read, never write, the project.** An option may read real project files or import real code. It never writes to them. It works on a copy in the scratch folder when it must change one.

## Steps
1. **One folder per option**, `option-<letter>-<slug>/`, in the scratch folder.
2. **The same sample input for every option.** Put the sample input in one place in the scratch folder (for example `sample/`) and have every option read it, so the options can be compared. Sample data does not count toward the size limit.
3. **Print the output to the terminal.** Each option prints what it produces on the sample input, plus whatever the comparison needs: timings, counts, the result itself. A comparison of algorithms may be code and printed output only.
4. **Run each option** with its run command, and copy a short excerpt of its output into the report.
