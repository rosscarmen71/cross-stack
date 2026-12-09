# Writing up the tickets

Opened by step 5 of `SKILL.md`, before the first ticket. One run leaves one `Critique Ticket`: a parent ticket with a sub-issue for each problem worth fixing. Use no labels.

## Where they go

* **On GitHub** (`gh repo view` works): real issues. The parent is an issue titled `Critique: <what it looked at>`, such as `Critique: src/shopping and what uses it`. Each problem is an issue linked to the parent as a sub-issue, with `gh api` on `repos/<owner>/<repo>/issues/<parent>/sub_issues`. That call takes the sub-issue's numeric `id` from `gh api repos/<owner>/<repo>/issues/<number>`, not its `#number`. The project is public when `gh repo view --json visibility` says `PUBLIC`.
* **Without GitHub:** Markdown files in the project, in one folder per run, `critique/<nn>-<slug>/`. `<nn>` is the next free two-digit number in `critique/`, starting at `01`, and `<slug>` names the target in a few lowercase words joined by `-`. The parent is `00-parent.md`. Each problem is a file numbered from `01` and named after the problem, such as `critique/01-recipe-app/01-minus-eggs.md`. Each file's first line is `Status: open`. The user closes one by changing that line to `Status: closed`.
* **The run folder exists on GitHub too** when a private file is needed, named the same way.
* **Before writing anything in `critique/`,** make git skip it on this computer. In a git project only, from the project root, add the line `critique/` to `.git/info/exclude` if it is not there yet. This also works in a worktree:

  ```sh
  if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    f=$(git rev-parse --git-path info/exclude); mkdir -p "$(dirname "$f")"; touch "$f"
    grep -qxF 'critique/' "$f" || { [ -z "$(tail -c1 "$f")" ] || echo >> "$f"; echo 'critique/' >> "$f"; }
  fi
  ```

  Change no tracked file, `.gitignore` included.

## Steps

1. **Read earlier parent tickets,** before the first ticket. On GitHub, every issue titled `Critique:` on this project, open and closed, with its sub-issues. Without GitHub, every `critique/*/00-parent.md` and its files.
2. **Make the parent ticket** right after reading them, before any attack, marked unfinished at the top, so a run that stops still leaves it.
3. **For each proven problem, in the order proven:**
   1. **Not worth fixing:** no sub-issue. "Worth fixing" is a judgment, not a number: it really hurts someone or keeps costing the user time, and fixing it is worth the work. The worse the damage, the less likely it has to be. When it was looked at and left out, it may get one line under "Left out on purpose". A messy file that works and nobody changes is left out.
   2. **Ticketed before:** an earlier sub-issue covers it. Still open: make nothing new, and link to it on the parent ticket. Closed by the user: make nothing, unless it broke again after a fix or got clearly worse. Then make a new sub-issue that links to the closed one and says what changed.
   3. **Same cause as a sub-issue in this run:** add it to that sub-issue's "The same mistake elsewhere".
   4. **A security risk a stranger could really use, on a public project:** write it only in a private file in the run folder, `critique/<nn>-<slug>/private-<problem>.md`, in the sub-issue layout. Nothing about it goes on GitHub: no sub-issue, no comment, and no hint on the parent ticket. Its cell in the Coverage Grid shows only the other results of that kind. The true mark is in the private file.
   5. **Otherwise:** make its sub-issue now, as below.
4. **Fill in the parent ticket** as the run goes.
5. **When the run finishes:** order the sub-issues worst first, and take off the unfinished mark. Worst means how badly it hurts someone or costs the user time. On GitHub, reorder with `gh api` on `repos/<owner>/<repo>/issues/<parent>/sub_issues/priority`. Without GitHub, renumber the files.
6. **When the run stops partway:** leave the unfinished mark, and the sub-issues in the order found.

## The parent ticket

In this order:

1. **Unfinished**, only while unfinished: one line at the top saying the run stopped, the kinds of attack it got through and the ones it never reached.
2. **What I found:** how many problems worth fixing of each kind (❌ Broken, 🏗️ Badly designed, 💡 Could be better), and the worst one in one sentence. A run that finds nothing says "0 problems worth a ticket".
3. **Close the ones you don't want.** One line: "Close the ones you don't want. What stays open is what you want done."
4. **What it tried.** With more than one part, a Coverage Grid: one row per part, one column per kind of attack, each cell ✔ held, ❌ broke with the ticket, 💭 a hunch, ? couldn't check, or — skipped. With one part, one row per kind of attack with its result. Under it, why each "couldn't check" and each "skipped", and which big choices it compared with an expert and the source for each. Never mark ✔ for what it did not try. After a no to the test team, name the parts that got only a light look.
5. **Hunches (not proven, no ticket):** one line each. "Fine" from `/cross-design` is not a hunch and is not listed.
6. **Left out on purpose:** one line each, only for problems looked at and not worth fixing.

A run that finds nothing still makes the parent ticket: 0 problems, what it tried, what it couldn't check, and its hunches.

## A sub-issue

The title starts with the kind's icon (❌, 🏗️ or 💡) and says the problem in plain words, such as `❌ A negative amount crashes the shopping list`. It can be read in about a minute. These sections, in this order:

1. **Why it matters:** who it hurts and how, in a sentence or two.
2. **What's broken**, **What's badly designed** or **What could be better:** the part and what goes wrong.
3. **Proof**, by kind:
   * ❌: numbered steps, then "What happened" and "What should have happened". Then the line "Broke the same way for a second, fresh agent following these steps", or how often, such as "broke in 2 of 5 runs, for 2 different agents".
   * 🏗️: the exact places, and the real trouble they caused, such as commits that fixed a missed copy. Then the line "/cross-design was asked: "Is this really a problem?" Yes."
   * 💡: what professionals do, the trusted source by name, and what the user would gain.
4. **Root cause:** the first place it goes wrong, with its file and line.
5. **The same mistake elsewhere:** other places with the same cause, or "None found".
6. **Blast radius:** what else it touches, in a line or two. Fill it with `blast-radius`, run in the throwaway copy, with the root cause as the change it looks at. Skip its step 6, which starts an `arena`: never run that.
7. **A better way (a suggestion):** one suggestion, not a design and not a fix. For 🏗️, it is `/cross-design`'s one better way, headed "A better way (a suggestion from /cross-design)", and it says the user can bring the ticket to `/cross-design` to compare designs.
