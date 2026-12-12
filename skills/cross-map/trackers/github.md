# Maps on GitHub Issues

Run every command from the project folder. `<map>` and `<ticket>` are issue numbers or URLs. The user never sees a number: show `[<name>](<url>)`, and never write `#12`, not even beside the name. Inside the user's own words, leave a `#12` as it is.

| On the map | On GitHub |
|---|---|
| Map | An issue labelled `cross-map:map`. Its title is the map's name, `Map: <short title>`. |
| Ticket | A sub-issue of the map. Its title is the ticket's name, `<Type>: <question or errand>`. |
| Type | The ticket's label: `cross-map:grill`, `cross-map:prototype`, `cross-map:research`, `cross-map:plan`, `cross-map:errand` or `cross-map:survey` |
| Waits for | GitHub's own "blocked by" |
| Taken | Open and assigned to someone |
| Notes, answer, reason, re-check, the user's words said later | Comments on the ticket |
| Map order | The order of the sub-issues |

These are the only labels a map and its tickets carry.

## Before the first map

1. `gh issue create --help` must list `--parent` and `--blocked-by`. If not, ask the user to update `gh`.
2. Run `gh label list --search "cross-map:" --json name`, and create each of the seven labels that is missing with `gh label create "cross-map:<type>" --description "<what it is>"`.

## Read

* **The map:** `gh issue view <map> --json title,body,url,state`
* **Every ticket, in map order:**

  ```sh
  gh api repos/<owner>/<repo>/issues/<map number>/sub_issues --paginate --jq '.[] | [.state, .issue_dependencies_summary.blocked_by, (.assignees | map(.login) | join(" ")), (.labels | map(.name) | join(" ")), .title, .html_url] | @tsv'
  ```

  The columns are its state, how many open tickets it waits for, who has taken it, its type, its name and its link. Write the owner and repo out, so that Claude Code can approve the command. A ticket is ready when it is `open`, waits for 0 and nobody has taken it. The number it waits for can be a few seconds behind a change. Right after a change, and before you take a ticket, check it with the next command, which is always current.
* **What a ticket waits for:** `gh issue view <ticket> --json blockedBy,assignees,state`. It waits for every ticket in `blockedBy` whose `state` is `OPEN`.
* **One ticket in full:** `gh issue view <ticket> --json title,body,comments,labels,assignees,blockedBy,blocking,url,state`
* **What relied on a decision:** read the comments of every ticket on the map that has an answer, and follow the `**Relied on:**` line of its latest one.

## Write

Pass every text with `--body-file -` and a quoted heredoc (`<<'EOF'`), so the shell expands nothing in it. Put every name in single quotes for the same reason, and write an apostrophe in it as `'\''`.

* **Make the map:** `gh issue create --title 'Map: <short title>' --label "cross-map:map" --body-file -`
* **Make a ticket:** `gh issue create --title '<Type>: <question or errand>' --label "cross-map:<type>" --parent <map> --body-file -`
* **Make it wait:** `gh issue edit <ticket> --add-blocked-by <other ticket>`. Make all the tickets first, then add what they wait for, because each needs its number.
* **Take it:** read what it waits for, and only if it is open, waits for nothing and has nobody assigned, run `gh issue edit <ticket> --add-assignee @me`.
* **Free it:** `gh issue edit <ticket> --remove-assignee <login>`
* **Add notes, an answer, a reason or a re-check:** `gh issue comment <ticket> --body-file -`
* **Close it:** comment first, then `gh issue close <ticket>`. Without an answer, add `--reason "not planned"`.
* **Reopen it:** `gh issue reopen <ticket>`, then free it. Tickets that wait for it are blocked again by themselves.
* **Change the map's text:** read the body again right before writing, because another chat may have changed it. Change only your own lines, then run `gh issue edit <map> --body-file -` with the whole body.

## The user's words

* **Can strangers read it?** Strangers can read the tracker when `gh repo view --json visibility` says `PUBLIC`.
* **`@name`:** put each `@name` in the user's words in code style, as `` `@name` ``, so that nobody gets a notification. Change nothing else.
* **Longer than one comment:** GitHub takes at most 65,536 characters in a comment or an issue's text. Split a longer message over comments that follow each other, each starting with `Part 1 of 2` and so on, and cut it only between words. The parts put back together must give the whole message, so nothing is lost at the joins. When the ticket is new, put the first part in its text and the rest in comments.

## Prototype files

Name them by their folder, as `prototype/<name>/ (this computer only)`. `/cross-prototype` saves them there, in the project's `prototype/` folder, which git skips, so they are never on GitHub and the path opens only on this computer.
