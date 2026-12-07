# Show a plan: `show-plan`

`show-plan` is a terminal command that opens a whole plan on one browser page: the plan, its demos, every Sub-plan and every Sub-plan's demos. You do not need Claude Code running to use it.

![Clicking through plan 12 in show-plan: the plan, two of its demos, Sub-plan 12.3 and that Sub-plan's own demo](images/show-plan.gif)

- [When to use it](#when-to-use-it)
- [Set it up once](#set-it-up-once)
- [Try it](#try-it)
- [Reading the sidebar](#reading-the-sidebar)
- [What updates by itself](#what-updates-by-itself)
- [If something goes wrong](#if-something-goes-wrong)

## When to use it

| You want to | Use |
|---|---|
| Look over a whole plan before you approve it or run `/cross-execute` | `show-plan 12` |
| Come back to a plan after a while, or walk someone else through it | `show-plan 12` |
| Compare the finished work with the demos you approved | `show-plan 12` |
| Find a plan's number, or see which plans are approved, paused or done | `show-plan` |
| Watch a plan fill in while you write it | Nothing: `/cross-plan` opens the Plan View for you |

## Set it up once

It needs Python 3 and nothing else. From the root of this repo:

```sh
echo "alias show-plan='$PWD/tools/show-plan'" >> ~/.zshrc
```

Then open a new terminal. If you use bash, write to `~/.bashrc` instead.

To skip the setup, run `tools/show-plan` from the root of this repo wherever this page says `show-plan`. That shows this repo's own plans.

## Try it

This repo has plans of its own, so you can try it here.

**1. List the plans.** Go to any folder inside the project and run `show-plan`:

```
$ show-plan
   1  done                  Write cross-research
   2  done                  Improve cross-plan's what
   ...
  12  approved              Create the cross-map skill
   ...

Open one with: show-plan <number>
```

**2. Open one.** Give it the plan's number:

```
$ show-plan 12
Plan 12: Create the cross-map skill
/Users/you/.cache/show-plan/Cross_Skills-3da52d62-plan-12.html
```

The page opens in your browser, showing the plan. The second line is where the page is saved.

**3. Click through it.** Everything in the sidebar opens on the right. Demos work as usual: click through a prototype, move between slides, play a video.

## Reading the sidebar

```
Plan
  Plan 12: Create the cross-map skill
Plan demos                             demos of the finished result
  04-cross-map-plan-view               the demo
    its spec                           what the demo cannot show
  05-cross-map-walk (video)
  08-cross-map-map-file (spec)         a spec with no visual demo
12.2 Map page                          one group per Task
  Sub-plan
  01-map-page (spec)                   the Task's own demo or spec
    uses 04-cross-map-plan-view.html   a plan demo this Sub-plan refers to
```

A plan without demos or Sub-plans yet shows only what it has. Files that a run writes, such as verdicts and the Execution Queue, are not listed. [What ends up on disk](plan-files.md) explains those.

## What updates by itself

| Change | What to do |
|---|---|
| The text of a plan, Sub-plan or spec | Nothing. The open page refreshes every 2 seconds |
| A demo | Click it again in the sidebar |
| A new demo or Sub-plan, or a new title | Run `show-plan 12` again |

`show-plan` only reads your project. It saves its pages in `~/.cache/show-plan/`, which you can delete at any time.

## If something goes wrong

| What you see | What to do |
|---|---|
| `no plan/ folder with plans here or in any folder above` | Go to a folder inside the project that has the plans |
| `no plan 99 in ...` | Run `show-plan` to see the numbers that exist |
| `command not found: show-plan` | [Set it up](#set-it-up-once), then open a new terminal |
| The page opens, but the right side cannot connect | Its server has stopped, for example after a restart. Run `show-plan 12` again |

The page reads your files through the Plan View server, which only your own computer can reach. `show-plan` starts it when needed and leaves it running. To stop it for every project, run `pkill -f serve-plan.py`.
