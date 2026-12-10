# Spec: `wayfinder` is gone

What Task 45.1 changes, file by file. The before and after is slide 8 of `../demos/03-today-and-after.slides.html`. Made with the spec playbook, because this is a removal with nothing new to look at.

## Behaviors

- **Given** the Task is built and the README's install steps were run, **when** the user types `/wayfinder` in a new chat, **then** no skill starts.
- **Given** the Task is built, **when** `python3 -m unittest test.test_doors` runs, **then** every test passes.
- **Given** the user reads the skill guide, **when** they look at the `cross-map` row, **then** it still says it is adapted from Matt Pocock's Wayfinder, and the name links to `https://github.com/mattpocock/skills`.

## Rules

1. `skills/third-party/matt_pocock/wayfinder/` does not exist, and `git ls-files skills/third-party/matt_pocock/wayfinder` prints nothing.
2. `~/.claude/skills/wayfinder` does not exist. The target folder was removed by `git rm`, never by following the link.
3. `rules/cross-doors.md` differs from before only by "`, `wayfinder`" removed from L41.
4. `docs/skill-catalogue.md` differs from before only in L8's last sentence, now "Adapted from [Matt Pocock's Wayfinder](https://github.com/mattpocock/skills)."
5. `skills/third-party/matt_pocock/THIRD_PARTY_LICENSE.md`, `grilling/` and `improve-codebase-architecture/` are byte for byte unchanged.
6. No other entry in `~/.claude/skills/` changes.

## Examples

| Input | Expected output |
|-------|-----------------|
| `ls ~/.claude/skills/wayfinder` | `No such file or directory` |
| `grep -c wayfinder rules/cross-doors.md` | `0` |
| The `cross-map` row of `docs/skill-catalogue.md` | ends with `Adapted from [Matt Pocock's Wayfinder](https://github.com/mattpocock/skills).` |
| `git diff --stat origin/main -- skills/third-party/matt_pocock/THIRD_PARTY_LICENSE.md` | nothing |

## Not shown in the demo

n/a
