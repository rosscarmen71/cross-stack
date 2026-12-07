# Maps on GitHub Issues

Run every command from the project folder. `<map>` and `<ticket>` are issue numbers or URLs. The user never sees a bare number: show `[<name>](<url>)`.

| On the map | On GitHub |
|---|---|
| Map | An issue labelled `cross-map:map`. Its title is the map's name. |
| Ticket | A sub-issue of the map. Its title is the ticket's name. |
| Kind | The ticket's label: `cross-map:grill`, `cross-map:prototype`, `cross-map:research`, `cross-map:plan` or `cross-map:errand` |
| Waits for | GitHub's own "blocked by" |
| Taken | Open and assigned to someone |
| Notes, answer, reason, re-check | Comments on the ticket |
| Map order | The order of the sub-issues |

These are the only labels a map and its tickets carry.

## Before the first map

1. `gh issue create --help` must list `--parent` and `--blocked-by`. If not, ask the user to update `gh`.
2. Run `gh label list --search "cross-map:" --json name`, and create each of the six labels that is missing with `gh label create "cross-map:<kind>" --description "<what it is>"`.

## Read

* **The map:** `gh issue view <map> --json title,body,url,state`
* **Every ticket, in map order:**

  ```sh
  gh api "repos/{owner}/{repo}/issues/<map number>/sub_issues" --paginate --jq '.[] | {number, title, url: .html_url, state, kind: [.labels[].name | select(startswith("cross-map:"))], taken_by: [.assignees[].login], open_blockers: .issue_dependencies_summary.blocked_by}'
  ```

  A ticket is ready when `state` is `open`, `taken_by` is empty and `open_blockers` is 0.
* **What a ticket waits for:** `gh issue view <ticket> --json blockedBy`
* **One ticket in full:** `gh issue view <ticket> --json title,body,comments,labels,assignees,blockedBy,blocking,url,state`
* **What relied on a decision:** read the comments of every ticket on the map that has an answer, and follow the `**Relied on:**` line of its latest one.

## Write

Pass every text with `--body-file -` and a quoted heredoc (`<<'EOF'`), so the shell expands nothing in it. Put every name in single quotes for the same reason, and write an apostrophe in it as `'\''`.

* **Make the map:** `gh issue create --title '<name>' --label "cross-map:map" --body-file -`
* **Make a ticket:** `gh issue create --title '<name>' --label "cross-map:<kind>" --parent <map> --body-file -`
* **Make it wait:** `gh issue edit <ticket> --add-blocked-by <other ticket>`. Make all the tickets first, then add what they wait for, because each needs its number.
* **Take it:** read the ticket, and only if nobody is assigned run `gh issue edit <ticket> --add-assignee @me`.
* **Free it:** `gh issue edit <ticket> --remove-assignee <login>`
* **Add notes, an answer, a reason or a re-check:** `gh issue comment <ticket> --body-file -`
* **Close it:** comment first, then `gh issue close <ticket>`. Without an answer, add `--reason "not planned"`.
* **Reopen it:** `gh issue reopen <ticket>`, then free it. Tickets that wait for it are blocked again by themselves.
* **Change the map's text:** read the body again right before writing, because another chat may have changed it. Change only your own lines, then run `gh issue edit <map> --body-file -` with the whole body.

## Files that go on their own branch

Link to them as `https://github.com/<owner>/<repo>/tree/<branch>/<path>`. `SKILL.md` says how to make the branch.
