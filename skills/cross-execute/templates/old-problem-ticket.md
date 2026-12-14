# Old Problem Ticket

The ticket the Execution Agent makes for an old problem the plan doesn't need and can't fix (`../playbooks/old-problems.md`, "Tickets"). It is a GitHub issue in the project's repo, labelled `old problem`. Without a remote, or without `gh`, it is the file `plan/plan-<id>/tickets/O<n>.md`, with the same title and body. Write it in plain words, for someone who has never read the code. An overtaken Check gets no ticket: it has its own question (`../SKILL.md`, "Overtaken Checks").

## Label

Every ticket has the label `old problem`. When the repo does not have it yet, create it first:

```sh
gh label create "old problem" --color FBCA04 --description "Found by /cross-execute; not fixed in that plan"
```

Then make the ticket:

```sh
gh issue create --label "old problem" --title "<title>" --body-file <the body file>
```

## Title

One of:

* `Old bug: <what is broken, in plain words>`
* `Bad test: <what it checks, in plain words>`
* `Test can't run: <what it checks, in plain words>`

## Body

These six parts, in this order:

| Part | What it holds |
|---|---|
| `## What's broken` | What is wrong, in plain words |
| `## How to see it` | The judge's command on the Baseline commit, and its output |
| `## Cause` | The file and line, or "not proven" |
| `## Checks that catch it` | Each Check it breaks, in plain words |
| `## Why it wasn't fixed now` | `Plan <id>, <title>, doesn't need this part: <why>`, or the repair that was tried and why it was not approved |
| `## Found` | The date, the plan and the Baseline commit |

## Example: an old bug

Title: `Old bug: profile photos don't upload`. Body:

````md
## What's broken
Uploading a profile photo shows an error, and nothing is saved.

## How to see it
```
$ npm test -- profile-photo     (on 4f2a91c)
✗ a profile photo uploads: expected 201, found 500
✗ a profile photo shows in the header: no image found
```

## Cause
`src/upload.js:31` reads the old size setting.

## Checks that catch it
- a profile photo uploads
- a profile photo shows in the header

## Why it wasn't fixed now
Plan 7, Waiting list, doesn't need this part: nothing in it uses photos.

## Found
2026-12-09, while building plan 7, on commit 4f2a91c.
````

## Example: a bad test

Title: `Bad test: the receipts page loads`. Body:

````md
## What's broken
The test of the receipts page passes one time and fails the next, with nothing changed.

## How to see it
```
$ npm test -- receipts     (on 4f2a91c, twice)
✓ the receipts page loads
✗ the receipts page loads: timed out after 1000 ms
```

## Cause
The test waits a fixed second for the page, instead of waiting for it to finish loading.

## Checks that catch it
- the receipts page loads

## Why it wasn't fixed now
Plan 7, Waiting list, doesn't need this part: nothing in it touches receipts. One repair and one redo were tried. Both only made the test wait longer, which would let a slow page pass, so a second agent did not approve either.

## Found
2026-12-09, while building plan 7, on commit 4f2a91c.
````

## Example: a test that can't run

Title: `Test can't run: prices come from the supplier`. Body:

````md
## What's broken
The test of supplier prices can't start: the project reads the supplier's address from a setting that no longer exists.

## How to see it
```
$ npm test -- supplier     (on 4f2a91c)
✗ prices come from the supplier: SUPPLIER_URL is not set
```

## Cause
Not proven.

## Checks that catch it
- prices come from the supplier

## Why it wasn't fixed now
Plan 7, Waiting list, doesn't need this part: nothing in it uses supplier prices. For the test to run, the project must name the supplier's test address in its settings again.

## Found
2026-12-09, while building plan 7, on commit 4f2a91c.
````
