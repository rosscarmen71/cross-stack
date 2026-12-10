# Job PR Template

A Job PR is written as a Task PR is (`../../cross-execute/templates/pr.md`: its nine parts, in that order, and its five never-OK rules), with no plan number. Three things differ.

## Title

`<type>(<scope>): <subject>`, at most 72 characters, plain words, no id in front.

| Title | |
|---|---|
| `test(recipes): first tests for adding, searching and sharing recipes` | OK |
| `test(recipes): add tests/test_search.py` | Not OK: a file name |

## Description

````md
## Bad news
- The shopping list shows eggs twice when two recipes need them. Its test, "two recipes with eggs show eggs once", stays red. I did not fix it.

## Why
You asked: "write tests for my recipe app, it has none".

## What you'll see
<before and after, as the Task PR template says>

## What changed
<a picture of the change itself: a table or a diagram>

## Try it
<the exact steps to see it working>

## Risk
<whether it is easy to undo, and what could break>

## Tests
<the checker's findings in plain words, then the Layer Snapshot when the layer leaves a Run Record>

## Not included
<what was left out, and why>

## Choices made for you
<each undecided choice, and why>

<sub>Opened by /cross-verification, with no plan. Only you can merge it.</sub>
````

A part with nothing to say is left out, as in a Task PR. The example below fills it for a project's first tests.

## Example

Title: `test(recipes): first tests for adding, searching and sharing recipes`. Body:

````md
## Bad news
- The shopping list shows eggs twice when two recipes both need them. Its test stays red, and I did not fix the app.

## Why
You asked: "write tests for my recipe app, it has none".

## What you'll see
| | Before | After |
|---|---|---|
| Tests | none | 24, in 4 parts |
| Something breaks | nothing tells you | a test fails and says what it expected |
| "show me my tests" | nothing to show | every part, with how many pass |

## What changed
| Part | Tested |
|---|---|
| Recipes | add ✓, edit ✓, delete ✓ |
| Search | by name ✓, by ingredient ✓ |
| Shopping list | one list from many recipes ✗ (the egg bug) |
| Sharing | not tested, see Not included |

## Try it
Run `python -m pytest`. Expect 23 passed and 1 failed. Then say "show me my tests".

## Risk
Easy to undo: only files under `tests/` and one line in `.gitattributes` were added. No app code changed.

## Tests
All 24 noticed: each thing was broken on purpose in a throwaway copy, and at least one test failed each time.

## Not included
Sharing: it needs a real outside service. The egg bug is not fixed.

## Choices made for you
Used `pytest`, since the project had no test framework and it is the most used for Python.

<sub>Opened by /cross-verification, with no plan. Only you can merge it.</sub>
````
