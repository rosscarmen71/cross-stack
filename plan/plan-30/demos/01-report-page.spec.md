# Spec: The report page

## Behaviors
- **Given** you asked for research yourself, **when** the report is finished, **then** one page opens with exactly what the text report says, in the same order: what it would follow, what is mostly agreed, each disagreement, official rules, all sources.
- **Given** a disagreement explained in full, **then** its camps sit side by side, one column each, in the same order of parts. Each column starts with a drawing of how that camp works.
- **Given** a disagreement, **then** every camp's drawing is the same kind (steps, a tree, a small mock-up, or before and after), whichever shows that topic best.
- **Given** a small disagreement, **then** it is one line and a link, and no camp is hidden.
- **Given** your idea is in the request, **then** a one-line summary sits at the top, and each comment on it sits in the margin beside the question it is about, with exactly one verdict: matches, change it, keep it, people disagree, or nothing to compare with.
- **Given** official rules, **then** they sit in their own box, styled apart from advice.
- **Given** a source, **then** it shows its date, and an old one is marked OLD.
- **Given** a guess, **then** it sits in a box labelled "Guess, not a fact". **Given** something only similar, **then** it sits in a box labelled "Similar, not the same". Both look clearly different from facts.
- **Given** brainstorming, **then** there is no pick, and the directions sit side by side.
- **Given** `research-options`, **then** the pick comes first, then the 2 to 4 ways side by side, then the ways left out with one line each.
- **Given** nearly everyone agrees, **then** the page says so first, shows the one way with the same parts as a camp, and says where it looked for people who disagree.
- **Given** hardly anyone wrote about it, **then** the page says so first, then where it looked, the closest thing, a marked guess, and what would change its mind.
- **Given** a one-fact answer, **then** the page is short: the answer and its sources.
- **Given** the run stopped partway, **then** a warning at the top names the missing part, and that part's place on the page is a marked empty box saying to ask again.
- **Given** the page is not saved, **then** the top says "not saved · say 'save that' in the chat to keep it".

## Rules
- The page says nothing the text report doesn't, and leaves out nothing it has.
- Nothing on the page is folded away.
- The page is one file, works with no internet, and loads nothing from elsewhere.
- An unsaved page is written only to the computer's temp folder, never into the project.
- A saved page sits beside its text, such as `research/03-login.html` next to `research/03-login.md`.
- A narrow window stacks camps and margin comments under each other, and nothing is cut off.
- Every word a newcomer wouldn't know is explained where it is first used, as in the text.

## Examples
| Input | Expected output |
|-------|-----------------|
| Login, your idea "passwords, at least 6 characters" | Passkeys picked. Two camps side by side, each drawn as steps. "People disagree" beside the camps, "Change it" beside the official rule |
| How long can a GitHub comment be? | A short page: 65,536 characters, 2 dated sources |
| Brainstorm ways to bring people back | 4 directions side by side, no pick |
| Store recipe photos | Pick A first, 3 ways side by side, 2 left out |
| Metric everywhere? | "Nearly everyone agrees" first, one way, where it looked |
| Tag recipes by "vibe" | "Hardly anyone has written about it", a similar box, a guess box |
| Login, stopped after 2 of 3 parts | Warning at the top, and a marked empty box where "stay signed in" would be |

## Not shown in the demo
- Every source, number and date is a made-up sample.
- The bar of case buttons and the "stopped partway" tick box exist only in the demo. A real page shows one report.
- How the page is made from the text report, and how it opens.
