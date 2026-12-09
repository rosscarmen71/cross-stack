# Spec: research-options

## Behaviors
- **Given** the user types `research-options` with one choice whose purpose is clear, **then** it asks nothing, says in one line what it is looking up, and starts `cross-research-chef` in the background.
- **Given** the purpose is unclear, **then** it asks one question with 2 to 4 answers to pick from.
- **Given** the request is not one choice, **then** it offers `find-best-practice` or `/cross-research` once before starting. A yes switches, and a no runs what was typed with no second offer.
- **Given** knowing what others do could change the pick, or it is unsure, **then** the run also does a best-practice piece with `find-best-practice`'s method, or reuses a best-practice report from the same request or chat, before it picks.
- **Given** the method runs, **then** the report follows `template.md`: 2 to 4 ways (never more than 5), each with how it works, who uses it, when it is good, what it costs and what to read first; then the ways left out, one line each; then one pick with why.
- **Given** only one good way exists, **then** the report shows it and says there is no real second, with no filler ways.
- **Given** the user said "save it", **then** `research/` is added to `.git/info/exclude` if missing before the run starts.

## Rules
- `SKILL.md` frontmatter has `disable-model-invocation: true`, and its description has no "Use when…" line. It has plan 23's shared line.
- A way is kept only if a respected team uses it and wrote about how it went, or a trusted source shows it working on a similar problem.
- Near-copies, ways nobody shows working, and ways that cannot work for the user are left out, each with one line saying why.
- The pick rests only on findings with 2 or more independent sources.
- No rule from `source-rules.md` is copied into these files.

## Examples
| Input | Expected output |
|-------|-----------------|
| `research-options which way should my recipe app save photos?` | 3 ways, 2 left out with reasons, one pick |
| `research-options which login should my recipe app use?` | A best-practice piece too, because what others do could change the pick |
| `research-options how do photo apps work, why are they slow, and which storage should I use?` | One offer of `/cross-research` |

## Not shown in the demo
- No research is run to test it. Its behavior is checked against its text.
