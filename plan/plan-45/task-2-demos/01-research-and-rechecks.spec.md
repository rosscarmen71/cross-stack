# Spec: Research in the ticket, and a second look at errand facts

What Task 45.2 changes, file by file. The before and after is slides 3 and 4 of `../demos/03-today-and-after.slides.html`. Made with the spec playbook, because these are skill text and a hook with nothing else to look at.

## Behaviors

- **Given** research is switched on and a research ticket's `/cross-research` call returns a 30,000-character report, **when** the chat records it, **then** the ticket gets one comment headed `## Research findings` holding the report unchanged, then the answer comment linking to it, and no branch, commit or push is made.
- **Given** the report is 90,000 characters, **when** the chat records it, **then** it is posted as two comments `Part 1 of 2` and `Part 2 of 2`, cut only between words, whose text put back together equals the report.
- **Given** an errand where the agent counted 212 recipes from a stale export file, **when** the fresh `Explore` agent counts 240 with the app's own list command, **then** the errand stays open, the chat shows both numbers and where each came from, and the agent looks again.
- **Given** the two counts agree, **when** the re-check returns, **then** the errand closes with the count and "re-checked by a fresh agent" in its answer.
- **Given** a map chat, **when** it runs `git commit` on a `research/…` branch or `git push origin research/x`, **then** the hook refuses it.

## Rules

1. `skills/cross-map/playbooks/research.md` holds no `Save:`, no `worktree`, no `commit` and no `push`; its "Switched off" note and "Never" section are word for word as before.
2. `skills/cross-map/SKILL.md` has no heading "Files On Their Own Branch" and no link to it; L28 reads as the Sub-plan's `How` says.
3. `skills/cross-map/playbooks/errand.md` step 4 reads as the Sub-plan's `How` says, and is the only step that changes besides "Leaves Behind" **Done:**.
4. The re-checker's prompt holds the fact to check and where to see it, and never the first result, the first agent's reasons or its transcript.
5. Both trackers' "Prototype files" sections say `/cross-prototype` makes the branch.
6. The hook: `research/…` commits and pushes are refused; `prototype/…` ones still allowed; the refusal message names only `prototype/…` (until 45.3).

## Examples

| Input | Expected output |
|-------|-----------------|
| `grep -c "Save:" skills/cross-map/playbooks/research.md` | `0` |
| `grep -n "principle-maker-never-has-the-last-word" skills/cross-map/playbooks/errand.md` | one line, in step 4 |
| Hook: `git commit -m x` on `research/recipe-sharing-share-links` | exit 2 |
| Hook: `git push origin prototype/x` | exit 0 |
| Hook: `git push origin research/x` | exit 2 |

## Not shown in the demo

- The recipe counts are made up; practice run 3 plants the stale export file.
- A real research run: research is switched off.
