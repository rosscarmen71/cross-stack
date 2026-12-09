# Principles

Principles are short rules the cross skills cite by name. Each one lives in its own `skills/principle-<name>/SKILL.md`. A step of a skill names the principles it applies; before the step's work, the agent reads each named file in full and says so in chat (`📖 Applying principle-<name>`).

This page covers every principle `/cross-plan` applies, as listed in the `## Principles` section of [its skill](../skills/cross-plan/SKILL.md), and every principle its interviews name at their start. Each entry gives the principle's rule, what it does, why it matters, what it asks of the agent, a diagram with a bad and a good example, and the principles it works with. The full list of principles is in the [skill catalogue](skill-catalogue.md).

**Index**

| Principle | One line | Used by |
|---|---|---|
| [`get-specific`](#principle-get-specific) | Push until every want holds a number, an example or a named thing; back off only on "it's fine". | cross-plan, grill-what |
| [`get-sharp`](#principle-get-sharp) | Turn long, jumbled wording into precise one-line rewordings, and cut needless complexity. | cross-plan, grill-what |
| [`get-measurable`](#principle-get-measurable) | Push until every want has a way to check it; back off only when none exists. | cross-plan, grill-what |
| [`clarify-first`](#principle-clarify-first) | When in doubt, ask; split broad questions, explain with a picture and ask again, and offer research only when outside facts would help. | cross-plan, grill-what, grill-how, grill-non-negotiables, grilling |
| [`prefer-visual-explanation`](#principle-prefer-visual-explanation) | Explain with a visual plus text whenever a visual can be made. | cross-plan, grill-what |
| [`demonstrate-understanding`](#principle-demonstrate-understanding) | Show a demo of the result and get feedback before building it. | cross-plan |
| [`exhaust-the-design-space`](#principle-exhaust-the-design-space) | Build several candidates and compare them side by side before committing to one. | cross-plan |
| [`experience-first`](#principle-experience-first) | Choose the user's experience over what is easier to build. | cross-plan |
| [`prefer-visual-verification`](#principle-prefer-visual-verification) | Verify user-facing behavior by driving the real surface and capturing what the user sees. | cross-plan, cross-verification |
| [`test-behavior-not-implementation`](#principle-test-behavior-not-implementation) | A Check asserts what users can observe, not how the code does it. | cross-plan, cross-verification |
| [`decompose-tasks`](#principle-decompose-tasks) | Break large work into pieces that verify on their own, and mark what can run in parallel. | cross-plan, cross-execute, cross-verification |
| [`shaping-or-settled-work`](#principle-shaping-or-settled-work) | While the shape is open, the better-organized way leads; once it is settled, the smallest change does. | cross-plan, grill-how, cross-verification |
| [`ask-only-real-choices`](#principle-ask-only-real-choices) | Show 2 to 4 good, clearly different options; the user decides what they would notice, the agent decides the rest and lists it. | grill-what, grill-how, grill-non-negotiables, grilling |
| [`work-like-a-professional`](#principle-work-like-a-professional) | Keep asking what a top professional, doing this exact thing, would do and ask. Push once, never bluff. | every skill and agent |

## principle-get-specific

> Apply when the user states a want with a vague word (better, faster, clean, enough, nice, soon, some) and you are about to accept it as the definition of what they want.

### What it does
Whenever the user says what they want, the agent looks for words that could mean many things, such as *better*, *faster*, *clean* or *enough*. It names the word and asks what it means here: a number, an example or a named thing, offering a guess the user can accept or correct. It keeps asking about that statement until it is concrete, or until the user says "it's fine". Then it stops on that statement only, keeps the answer as given and marks it 🟡.

### Why it matters
A vague word looks clear to the person who said it, because they can see the picture in their head. The agent cannot. It fills the gap with a guess, builds the guess, and the user finds out at review time. One more question during planning costs far less than a round of "that's not what I meant" after the work is built.

### What it asks of the agent
- Check each statement for vague words before accepting it, and name the word you are asking about.
- Ask with a concrete guess ready: "Faster than what? Under 2 s on a 4G phone?"
- Keep asking on the same statement until it is concrete.
- Back off only when the user says "it's fine" (or "ok", "good enough", "move on"), and only on that statement. Mark the answer 🟡 in the read-back and the plan.

### How it gets that across
![The loop one statement goes through: a vague word leads to a question with a guess; a still-vague answer loops back; the only exits are a concrete answer or the user's "it's fine", kept and marked 🟡](images/principle-get-specific.svg)

- **Bad:** "The page should load faster." "Got it." Nothing in that can be built to or checked.
- **Good:** "The page should load faster." "Faster than what? Today it takes about 4 s on a laptop. Under 2 s? Under 1 s?" "Under 2 s on a 4G phone."

### Related
`get-measurable` picks up where this one stops: a concrete statement still needs a way to check it. `get-sharp` works on the wording, not the content, and never pushes the user.

## principle-get-sharp

> Apply when the user's wording is long, jumbled, logically muddled or more complex than the idea it carries, and you are about to restate it or act on it.

### What it does
When the user's wording is long or tangled, the agent does not guess what it means. It offers 2 or 3 short rewordings, each a different reading, and asks which one the user meant. Along the way it drops clauses that change nothing, splits a sentence that holds two wants, and points out a contradiction instead of smoothing it over.

### Why it matters
A tangled sentence can hold two wants, a contradiction or a condition that changes nothing. Acting on it means acting on one reading of it, picked silently. Short rewordings put the readings side by side, so the user picks the right one in seconds.

### What it asks of the agent
- Offer 2 or 3 one-line rewordings, each a different reading, and ask which one is meant.
- Cut what changes nothing, split what holds two wants, name a contradiction.
- Keep the plan's own wording sharp the same way.
- Never ask for more content. Numbers, examples and ways to check belong to `get-specific` and `get-measurable`.

### How it gets that across
![Long, jumbled wording is trimmed and split, then offered back as 2 or 3 one-line rewordings; the user picks one and a single sharp statement remains. The principle never asks for more content](images/principle-get-sharp.svg)

- **Bad:** "I want it to be quick but also thorough, unless it's a big one, then whatever makes sense." The agent replies "Understood" and picks one reading.
- **Good:** "Did you mean: (a) small requests get a short interview, large ones a full one; (b) every request gets a full interview, done quickly; or (c) you decide the depth each time?"

### Related
`get-specific` and `get-measurable` ask for what is missing; this one only reshapes what is already there. `clarify-first` asks the follow-up when even the readings are unclear.

## principle-get-measurable

> Apply when the user states a want, a success criterion or a failure, and nothing in it says how anyone could check that it was met.

### What it does
For every want, success or failure the user names, the agent asks how anyone could check it was met: a threshold, a count, a test a person or a script can run, a yes or no someone can observe. It offers a candidate check the user can accept or correct. If the user says no measurable way exists, it keeps the statement as given, marks it 🟡 and says plainly that it will be judged by eye.

### Why it matters
A want nobody can check is argued about at the end instead of settled at the start. In the cross skills every requirement becomes a Check that a Judge runs, so a want with no way to check it either gets a weak Check or none at all.

### What it asks of the agent
- For each want, ask how it could be checked, with a candidate ready.
- Keep asking until there is a check, or the user says none exists.
- When none exists, mark the statement 🟡 and say it will be judged by eye.

### How it gets that across
![A want with no way to check it leads to a question offering a check; the exits are a named check (a threshold, a count, a test, a yes or no) or the user's "no measurable way", marked 🟡 and judged by eye](images/principle-get-measurable.svg)

- **Bad:** "The docs should be clear." Written into the plan as is; nobody can say when it is met.
- **Good:** "How would we know the docs are clear? A new contributor sets up the project in under 10 minutes using only the README?" "Yes, that."

### Related
`get-specific` makes a statement concrete first; this one makes it checkable. `prefer-visual-verification` and `test-behavior-not-implementation` shape the Check that comes out of it.

## principle-clarify-first

> Apply when the request is not yet sharp, a question is too broad, the user lacks background or doesn't understand, or a recommendation would be a guess, and you are about to answer, recommend or move on.

### What it does
When in doubt, the agent asks rather than guesses. A question that is too broad, or that got a vague answer, comes back split into smaller questions in the next round, each with a recommendation, without the user having to ask. When the user lacks the background for a question, the agent explains it with a picture and asks the same question again. If the user is lost a second time on the same topic, the agent explains it another way and offers to find a good outside explanation. Research is offered only when outside facts would help or the agent's recommendation would be a guess. Reading one or two trusted pages needs no yes; a bigger search does.

### Why it matters
A follow-up costs one message. A wrong assumption costs a rebuilt plan and a user who has to repeat themselves to be understood. A broad question makes the user do the breaking down, and being lost twice usually means the agent is leaving something out. An offer of research on every explanation is noise, so it comes only when it would change the answer.

### What it asks of the agent
- Ask the follow-up whenever the request is not yet sharp.
- Split a broad or vaguely answered question in the next round, unasked.
- Explain with a picture, then ask the same question again. On a second confusion, explain differently and offer an outside explanation.
- Offer research only when outside facts would help or the recommendation is a guess, and say it is a guess.
- Read one or two trusted pages without asking and name them in one line. Run a bigger search only on a yes.

### How it gets that across
![A request that is not sharp, a question too broad, a user who lacks background or doesn't understand, or a recommendation that would be a guess: a broad question is split in the next round, a missing background is explained with a picture before the same question is asked again, a second confusion gets a different explanation and an offer of an outside one; research is offered only when outside facts are needed or the pick is a guess, with one or two trusted pages read without asking and a bigger search only on a yes](images/principle-clarify-first.svg)

- **Bad:** "Give me options for storing the settings." The agent lists three options, explains each, and ends every reply with "Want me to research this? (yes/no)", even when nothing outside the project would change the answer.
- **Good:** The agent splits the question into "who edits the settings?" and "should they sync between devices?", draws the three options, and asks again. Unsure how similar tools sync settings, it reads one trusted page, names it in one line, and says which part of its pick is still a guess.

### Related
`prefer-visual-explanation` sets the form of the reply; this one sets what it must ask and offer. `get-sharp` is the tool for a request that is unclear because of its wording.

## principle-prefer-visual-explanation

> Apply whenever you explain, compare, propose or ask the user something that can be drawn: options, a situation or problem, a flow, a before and after, a structure or a layout.

### What it does
Whenever something the agent explains, compares or proposes can be drawn, the reply contains a visual plus text that says what it shows. It picks the lightest form that carries the idea: a table to compare options, ASCII or a diagram for a flow or a structure, a before and after for a change, an HTML mockup when layout, color or motion matter. A visual is left out only when none makes sense, such as a yes or no or a single fact.

### Why it matters
Most people understand a picture with an example faster than a paragraph. Prose makes the reader build the picture in their head, and they often build the wrong one. A visual lets them see the difference at a glance and point at what is wrong. In cross-plan it starts at step 0, with the Plan View that shows the plan and its demos on one page as they are written.

### What it asks of the agent
- Ask "can this be drawn?" before every explanation, comparison, proposal and question, each one on its own.
- Draw the situation or problem behind a question too, one small picture per case with its result, not only the options.
- If yes, include the lightest visual that carries it, plus text on what to notice. The two say the same thing.
- Skip the visual only when none makes sense, never because text was quicker.

### How it gets that across
![About to explain, compare or propose: if it can be drawn, options become a table, a flow or structure an ASCII sketch or diagram, a change a before and after, and layout, color or motion an HTML mockup, each shown with text on what to notice; if not, text only](images/principle-prefer-visual-explanation.svg)

- **Bad:** Three ways to lay out a settings page, described in three paragraphs.
- **Good:** The same three layouts as ASCII sketches side by side, with one line under each on what to notice.

### Related
`prefer-visual-verification` is the same idea for Checks: proving what the user sees, rather than explaining to the user. `clarify-first` adds asking the same question again after the visual.

## principle-demonstrate-understanding

> Apply when a request has been defined and you are about to plan or build it, before any work on the real result begins.

### What it does
Once a request is defined, the agent shows a demo of the result before building it: a mockup, a mock transcript, a sample output, a clickable prototype. The user says "yes, that" or "no, not that". Corrections go back into the definition and the demo, and the real work starts only from a result the user has already seen. In cross-plan this is the demo menu: only good, clearly different ideas, then after each approved demo any new ones and "another, or enough?".

### Why it matters
Agreeing on words is not agreeing on a result. Two people can accept the same sentence and picture different screens. The gap shows only once the thing is built, unless a demo shows it first, when changing course costs almost nothing.

### What it asks of the agent
- Show a demo of the result before any work on the real result begins.
- Make it concrete enough that the user can point at it.
- Feed every correction back into the definition, and rebuild the demo.
- In cross-plan, offer the demo menu, and end the loop only on the user's "enough".

### How it gets that across
![A defined request leads to a demo menu, then one demo; "no, not that" fixes the definition and the demo; "yes, that" asks "another, or enough?"; "another" returns to the menu, and "enough" starts the build from a result the user has seen](images/principle-demonstrate-understanding.svg)

- **Bad:** "Add a week view." The agent builds the week view, and the user sees it for the first time in the pull request.
- **Good:** The agent offers three demos (a mockup, an empty-week state, a mobile layout), builds the mockup, the user says "weeks start on Monday", the demo is fixed, and the user says "enough".

### Related
`exhaust-the-design-space` puts several candidates side by side inside one demo or decision. `prefer-visual-explanation` covers explaining along the way.

## principle-exhaust-the-design-space

> Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes and compare side by side before committing.

### What it does
When a decision has no precedent in the project, the agent does not take the first idea. It builds 2 or 3 competing candidates as quick prototypes, compares them side by side, and only then commits to one, keeping the best parts of the others. It applies to product decisions that depend on feel as much as to architecture. In cross-plan it is the demo menu and new demo ideas, holding only good, clearly different ones, and the options offered for `how`.

### Why it matters
The first idea is rarely the best, and with nothing to compare it to, nobody can tell. Prototypes are cheap; a wrong choice built into the real code is not.

### What it asks of the agent
- For a new decision, prepare 2 or 3 real candidates, not one candidate and two straw men.
- Show them side by side, so the differences are visible.
- Commit to one only after the comparison.

### How it gets that across
![A new decision with no precedent branches into three candidates, each built as a prototype; they are compared side by side, and one is committed to, keeping the best parts of the others](images/principle-exhaust-the-design-space.svg)

- **Bad:** "Here is the layout for the new dashboard." One option, so there is nothing to compare.
- **Good:** "Here are three layouts as small prototypes: cards, a table, a timeline. The timeline shows the order best; the cards read best on a phone."

### Related
`demonstrate-understanding` shows the chosen result before it is built. `experience-first` decides between candidates when ease of building pulls the other way.

## principle-experience-first

> Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones.

### What it does
When a choice trades the user's experience against what is easier to build, the agent recommends the user's experience. It prefers fewer features, each polished, to more rough ones, and explains the impact from the user's side. "The user" is whoever consumes the work: the end user of a screen, the colleague who imports a library, the engineer who maintains the code next.

### Why it matters
Convenience for the builder is paid for by every user, every time they use the result. A polished core that does three things well is used; a rough tool that does ten things is worked around.

### What it asks of the agent
- When a `how` choice trades experience against convenience, recommend the experience.
- Justify every feature, control and option; cut what does not serve the core use.
- Get the details right: feedback, error states, alignment.
- Explain each trade-off in terms of what the user will notice.

### How it gets that across
![A trade-off between the user's experience and what is easier to build: not ten rough features, but three polished ones, explained from the user's side, where the user is whoever consumes the work](images/principle-experience-first.svg)

- **Bad:** "The error just prints the stack trace; a friendly message would take another file."
- **Good:** "The error says which setting is wrong and how to fix it. It takes one more file, and every user who mistypes a setting sees the difference."

### Related
`exhaust-the-design-space` produces the candidates this principle chooses between. `demonstrate-understanding` lets the user feel the experience before it is built.

## principle-prefer-visual-verification

> Apply when choosing how to verify user-facing behavior (a UI, a CLI, an API response a person reads). Drive the real surface and capture what the user would see; fall back to internal Checks only when the surface cannot be driven, and say why.

### What it does
When behavior is something a user sees, the strongest proof drives the real surface the way the user would (clicks, typing, running the command) and captures what they see: a screenshot, a recording, a terminal transcript. That capture is stored as Evidence anyone can review without running it again. A Check on internals is used only when the surface cannot be driven, and the reason is written in the Coverage Map. In cross-plan it shapes the `final verification` items written in step 1.4.

### Why it matters
A Check on internals can pass while the screen is blank. Only a Check that looks where the user looks proves what the user gets, and its capture can be compared side by side with the approved demo.

### What it asks of the agent
- For user-facing behavior, write `final verification` items a Judge can check by driving the real surface.
- Capture the action and the state that follows it, not only the final screen.
- When the user judges a result, show the capture, expected and actual side by side, instead of describing it.
- Fall back to internal Checks only when the surface cannot be driven, and record why.

### How it gets that across
![User-facing behavior to verify: if the real surface can be driven, drive it like a user and capture what they see as Evidence anyone can review; if not, an internal Check, the weaker proof, with the reason written in the Coverage Map](images/principle-prefer-visual-verification.svg)

- **Bad:** "The empty week shows the message" is checked by calling the function that returns the message.
- **Good:** The Check opens the week view on an empty week in a browser, takes a screenshot, and confirms "Nothing planned this week" is visible.

### Related
`prefer-visual-explanation` is the same idea when explaining to the user. `test-behavior-not-implementation` decides what any Check asserts.

## principle-test-behavior-not-implementation

> Apply when you write, change, or keep a test. Assert what the code's users can observe, so that the test fails when that behavior breaks and keeps passing when only the internals change.

### What it does
A test is a claim about what users of the code can observe: what it returns, the errors it raises, state they can read back, effects on outside systems. Each test is judged against two imagined edits. If the behavior breaks, the test must fail. If only the internals change, it must still pass. A test that fails either is rewritten or deleted. In cross-plan, every `final verification` item, for the plan and for each Task, describes what the user can observe, not how the code does it.

### Why it matters
A test pinned to the internals breaks on every harmless refactor, and people learn to ignore it. A test with a loose assertion passes while the behavior is broken. Either way it proves nothing about what users get.

### What it asks of the agent
- Write requirements and Checks in terms of what the user can observe.
- Drive the code through its public interface, with the expected value taken from the requirement.
- Judge each test against the two imagined edits, and rewrite or delete the ones that fail either.

### How it gets that across
![A test is asked two questions: imagine the behavior breaks, does it fail? Imagine only the internals change, does it still pass? Two yeses keep it; a no on either means it proves nothing or is pinned to the code, and it is rewritten or deleted](images/principle-test-behavior-not-implementation.svg)

- **Bad:** "The save button calls `writeSettings()` once." Renaming the helper breaks the test; saving the wrong value does not.
- **Good:** "After the user changes the theme and reloads, the theme is still dark."

### Related
`prefer-visual-verification` says where a user-facing Check should look. `get-measurable` makes sure there is something observable to assert.

## principle-decompose-tasks

> Apply when a unit of work is large enough that one pass would be hard to verify or review (a whole verification layer, a plan, a sweep). Break it into modular sub-tasks and mark which can run in parallel and which must run in sequence. The breakdown is not a decision to spawn sub-agents.

### What it does
Before starting large work, the agent breaks it into modular pieces, each with its own definition of done, its own files and its own Check. Then it marks how they relate: two pieces are sequential when they touch the same files or one needs what the other makes; every other pair is parallel-safe. In cross-plan, step 4 breaks the plan into Tasks this way, and the Road Map records which wait for which.

### Why it matters
Large work done in one pass is hard to verify, hard to review and easy to drift. Small pieces are each finished and verified on their own, and marking which are independent lets an executor work on several at once without them stepping on each other. Whether anything actually runs in parallel is decided later, by the run.

### What it asks of the agent
- Split large work into pieces that each have their own done, files and Check.
- Mark every dependency: shared files or one piece needing another's output means sequential.
- Where two pieces would share a file, split the file or the piece first.

### How it gets that across
![Work too large to verify in one pass splits into pieces A, B and C, each with its own done, files and Check; A and B share nothing and are parallel-safe, while C needs B's output and waits for it](images/principle-decompose-tasks.svg)

- **Bad:** One Task, "add the week view", that touches every file and can only be checked once everything is done.
- **Good:** Task 7.1 (the data), Task 7.2 (the layout), both parallel-safe, and Task 7.3 (the empty-week message), which waits for 7.2 because it changes the same file.

### Related
`test-behavior-not-implementation` shapes each piece's Check. `separate-before-serializing-shared-state`, in the [catalogue](skill-catalogue.md), says how to split a piece that would share a file.

## principle-shaping-or-settled-work

> Apply at a step that names it, before deciding how to arrange or change code or skills. Says whether good organization leads (Shaping Work) or the smallest change does (Settled Work), and what a build may repair by itself.

### What it does
Two good habits pull against each other. Deep modules hide a lot behind a simple interface and keep things that change together in one place. Less is more asks for the smallest change and nothing extra. This principle picks which one leads by asking what kind of work is under way. When there is more than one sensible way to arrange the pieces, and other parts will depend on the choice, it is Shaping Work and the better-organized way leads. Otherwise it is Settled Work and the smallest change that really solves it leads. In cross-plan, working out the `how` in steps 3 and 3.1 is Shaping Work, and making the Tasks in steps 4, 4.1 and 4.4 is Settled Work.

### Why it matters
A shape is cheap to get right before anything leans on it and expensive to redo afterwards, so a tidy shape pays off for as long as the code lives. Once the shape is settled, extra reorganizing only adds risk and review to a change that should be small, and a build that quietly redesigns can break what the user specified.

### What it asks of the agent
- Decide first whether the work is Shaping or Settled. Being new does not make it Shaping.
- In Shaping Work, put the better-organized option first, recommend it, and give each option its cost. The user still chooses, and is asked again the next time.
- In Settled Work, make the smallest change that solves the problem, and name any other mess in one line instead of tidying it.
- Turn tidying the user agreed to into its own Task, ahead of the rest.
- During a build, keep everything the plan specifies. Ask before a Major Change when Hands-on, and report it first when Hands-off.

### How it gets that across
![Is there more than one sensible way to arrange it, with other parts depending on it? Yes is Shaping Work, where good organization leads with the tidiest way first and recommended; no is Settled Work, where less is more and the smallest change solves it](images/principle-shaping-or-settled-work.svg)

- **Bad:** Asked how calendar colors should be saved, the agent lists three ways in no order (a color column on each event, a separate list of color rules, colors kept only in the browser) and asks which one.
- **Good:** It says this is Shaping Work because the week view and the reminders will both depend on it. It puts the separate list of color rules first as recommended, gives each way its cost, and notes in one line that the reminder code repeats the date logic, without touching it.

### Related
`exhaust-the-design-space` produces the options this principle puts in order. `decompose-tasks` makes agreed tidying a Task of its own. `foundational-thinking` and `laziness-protocol`, in the [catalogue](skill-catalogue.md), are the two habits it chooses between.

## principle-work-like-a-professional

> Apply from the start of every skill and agent, whenever you clear something up, make a decision, shape a design, do the work or check it. Typed by the user, it lists what a top professional would do that their request doesn't ask for.

### What it does
Every skill and agent keeps asking one question: what would someone at the top of their field, doing this exact thing, do here, and what would they ask? It reads the principle once when it starts, and the question then shapes its questions, choices, work and checks all the way through. You notice better questions and choices. A typo gets no word about professionals.

### Why it matters
You should not have to be the expert to get expert work. An agent left to itself asks about what's on the surface and does exactly what was written. A top professional asks what the work is really for, guards what can go wrong, and knows what would prove it right.

### What it asks of the agent
- Picture an expert of the same size and purpose as the work, not a huge company.
- Do what the request needs to really work, and say why. Ask before an extra. Working alone, put extras in the report.
- Push once, and a second time only if the damage can't be undone. Then drop it.
- Unsure? Read one or two trusted pages. Ask before a big search.
- Never say "a professional would" about a big choice without a source you can name. Otherwise say you are guessing.

### How it gets that across
![One request, "a command that deletes old sketch files", two outcomes: without the principle it deletes old sketches in any folder, or also builds a 30-day undo bin nobody asked for; with it, it refuses any folder outside plan/ and says why, and its report lists the undo bin as an idea, not built](images/principle-work-like-a-professional.svg)

- **Bad:** asked to "make the Plan View nicer", the agent asks "What colour should the header be?" and "Sidebar left or right? A professional would put it left."
- **Good:** "When you open it, what are you trying to find first?" and "Sidebar or tabs? I'm guessing here, with no source: a sidebar, because you jump between many files."

### Related
`get-sharp` works only on what you already said. This one brings up what you didn't think to ask. `clarify-first` asks the follow-up. This one makes it the follow-up an expert would ask.

## principle-ask-only-real-choices

> Apply whenever you are about to give the user multiple choice, or a choice comes up that someone has to make.

### What it does
When an interview gives you multiple choice, it shows only 2 to 4 good options that really differ, never more than 5, and says which one it would pick and why. When only one answer is good, it says so and asks whether you agree. It also sorts every choice in two. A choice you would notice, in what you see, wait for, pay, lose or have to do, is put to you. The agent decides every other choice itself and lists it under "I decided these" in the read-back, hard-to-undo picks first and marked ⚠.

### Why it matters
A long list of near-copies makes you do the filtering the agent should have done. A question about a field name you will never see makes you guess, and a guess written down as your wish is worse than the agent's own reasoned pick. Plenty of choices you would never notice still matter a lot, so they are shown rather than hidden, and you can object before you agree.

### What it asks of the agent
- Show 2 to 4 good, clearly different options, never more than 5, and drop near-copies and weak ones without listing them.
- Recommend one, with why. With only one good answer, say so and ask.
- Put to the user only the choices they would notice, and decide the rest.
- List every choice it made under "I decided these", the hard-to-undo ones first, marked ⚠, each with one line on why.
- Never record its own choice as something the user asked for.

### How it gets that across
![A choice comes up: if the user would notice it, they are asked with 2 to 4 good options and one recommended; if not, the agent decides it; both end in the read-back, where "I decided these" lists the agent's picks with the hard-to-undo ones first and marked; never seven near-copy options, or a question about a field name](images/principle-ask-only-real-choices.svg)

- **Bad:** Asked to give each calendar event a color, the agent asks "Store the color as a hex code or a name?", then lists seven palettes, three of them nearly the same.
- **Good:** It asks one question you would see, with three clearly different palettes drawn side by side and one recommended. Its read-back ends with "I decided these: ⚠ each event keeps its own color, so old events don't change if the palette does; colors are saved as hex codes."

### Related
`exhaust-the-design-space` produces the candidates; this one decides how many reach the user and which choices are theirs at all. `clarify-first` asks the follow-up; this one keeps the follow-ups to what the user would notice.
