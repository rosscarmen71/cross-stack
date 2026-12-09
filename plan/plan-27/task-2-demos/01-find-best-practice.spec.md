# Spec: find-best-practice

## Behaviors
- **Given** the user types `find-best-practice` with a question whose purpose is clear, **then** it asks nothing, says in one line what it is looking up, and starts `cross-research-chef` in the background.
- **Given** the user types `find-best-practice` with a question whose purpose is unclear, **then** it asks one question with 2 to 4 answers to pick from, and starts once answered.
- **Given** the user types only `find-best-practice` in a chat with one topic, **then** it uses that topic and says in one line what it is looking up. In a new chat, or when several things were discussed, it asks what to look up.
- **Given** the request is really one choice, **then** it offers `research-options` once before starting. Given it needs several kinds of research, it offers `/cross-research` once. A yes switches, and a no runs what was typed with no second offer.
- **Given** the user said "save it", **then** before starting it adds `research/` to `.git/info/exclude` if missing, and the brief says to save to `research/<nn>-<slug>.md`.
- **Given** the brief reaches the Research Agent, **then** it lists the absolute paths of `method.md`, `template.md`, `skills/cross-research/source-rules.md` and the scope file for the part.
- **Given** the method runs, **then** the report follows `template.md`: what it would follow and why, what is mostly agreed, each disagreement with its camps, and official rules apart from advice. A comparison with the user's plan adds one comment per question and one line at the top.
- **Given** the user is brainstorming, **then** the report lists directions with why, and makes no pick.

## Rules
- `SKILL.md` frontmatter has `disable-model-invocation: true`, and its description has no "Use when…" line.
- `rules/cross-doors.md`, when it exists, lists `find-best-practice` as a door with one job.
- `SKILL.md` has the line plan 23 adds to every skill.
- `method.md` searches official rules and standards, then the maker's own guide, then named teams' write-ups and talks, and uses forums only to confirm that something is common.
- `method.md` tells camps from conflicts with `source-rules.md`'s test, and fills the camp block for each camp.
- A disagreement gets the full camp block when picking the other side would change what the user does. Otherwise it gets one line and a link.
- The 5 plan comments are exactly: matches (with a link to someone who does it), change it, keep it, people disagree (and the nearest camp), nothing to compare with. "Change it" when the reason behind the usual way is true for the user, and "keep it" when it is not.
- No rule from `source-rules.md` is copied into these files.

## Examples
| Input | Expected output |
|-------|-----------------|
| `find-best-practice how do apps usually let people log in?` | No question. A report that opens with what it would follow |
| `find-best-practice should my app use passkeys or passwords?` | One offer of `research-options` |
| `find-best-practice my plan: …, at least 6 characters` | "Change it" beside the official-rules question |
| `find-best-practice I'm brainstorming: …` | Directions, no pick |

## Not shown in the demo
- No research is run to test it. Its behavior is checked against its text.
