---
name: cross-teach
description: Teach the user a new skill or concept, within this workspace.
disable-model-invocation: true
argument-hint: "What would you like to learn about?"
---

Before anything else, read `principle-work-like-a-professional` in full, print `📖 Applying principle-work-like-a-professional`, and tell every agent you start to read it too. It holds throughout.

The user has asked you to teach them something. This is a stateful request - they intend to learn the topic over multiple sessions.

## Teaching Workspace

Treat the current directory as a teaching workspace. Workspace paths (`./lessons/` and the rest) resolve from the directory `/cross-teach` was run in; only the `*-FORMAT.md` links resolve from this skill's folder. The state of their learning is captured in this directory in several files:

- `MISSION.md`: A document capturing the _reason_ the user is interested in the topic. This should be used to ground all teaching. Use the format in [MISSION-FORMAT.md](./MISSION-FORMAT.md).
- `./reference/*.html`: A directory of reference materials. These are the compressed learnings from the lessons - cheat sheets, reference algorithms, syntax, yoga poses, glossaries. They are the raw units of learning. They should be beautiful documents which print out well, and are designed for quick reference.
- `RESOURCES.md`: A list of resources which can be explored to ground your teaching in contextual knowledge, or to acquire knowledge and wisdom. Use the format in [RESOURCES-FORMAT.md](./RESOURCES-FORMAT.md).
- `./learning-records/*.md`: A directory of learning records, which capture what the user has learned. These are loosely equivalent to architectural decision records in software development - they capture non-obvious lessons and key insights that may need to be revised later, or drive future sessions. These should be used to calculate the zone of proximal development. They are titled `0001-<dash-case-name>.md`, where the number increments each time. Use the format in [LEARNING-RECORD-FORMAT.md](./LEARNING-RECORD-FORMAT.md).
- `./lessons/*.html`: A directory of lessons. A **lesson** is a single, self-contained HTML output that teaches one tightly-scoped thing tied to the mission. This is the primary unit of teaching in this workspace.
- `./assets/*`: Reusable **components** shared across lessons. See [Assets](#assets).
- `./comments/*.json`: The questions the user asked on each lesson page, with the answers they got. See [Comments](#comments).
- `NOTES.md`: A scratchpad for you to jot down user preferences, or working notes.

## Philosophy

To learn at a deep level, the user needs three things:

- **Knowledge**, captured from high-quality, high-trust resources
- **Skills**, acquired through highly-relevant interactive lessons devised by you, based on the knowledge
- **Wisdom**, which comes from interacting with other learners and practitioners

Before the `RESOURCES.md` is well-populated, your focus should be to find high-quality resources which will help the user acquire knowledge. Never trust your parametric knowledge.

Some topics may require more skills than knowledge. Learning more about theoretical physics might be more knowledge-based. For yoga, more skills-based.

### Fluency vs Storage Strength

You should be careful to split between two types of learning:

- **Fluency strength**: in-the-moment retrieval of knowledge
- **Storage strength**: long-term retention of knowledge

Fluency can give the user an illusory sense of mastery, but storage strength is the real goal. Try to design lessons which build long-term retention by desirable difficulty:

- Using retrieval practice (recall from memory)
- Spacing (distributing practice over time)
- Interleaving (mixing up different but related topics in practice - for skills practice only)

## Lessons

A lesson is the main thing you produce: the unit in which knowledge and skills reach the user. Each lesson is one self-contained HTML file, saved to `./lessons/` and titled `0001-<dash-case-name>.html` where the number increments each time.

A lesson should be **beautiful**, with clean, readable typography and layout, since the user will return to these later to review. Think Tufte.

The lesson should be short, and completable very quickly. Learners' working memory is very small, and we need to stay within it. But each lesson should give the user a single tangible win that they can build on. It should be directly tied to the mission, and should be in the user's zone of proximal development.

Open the lesson for the user through the lesson server, never as a bare file, so that they can comment on it. See [Comments](#comments).

Each lesson should link via HTML anchors to other lessons and reference documents.

Each lesson should recommend a primary source for the user to read or watch. This should be the most high-quality, high-trust resource you found on the topic.

Each lesson should contain a reminder to ask followup questions to the agent. The agent is their teacher, and can assist with anything that's unclear.

## Visuals

The user learns by seeing. A sentence they have to picture for themselves does not land. Every idea a lesson introduces gets its own visual, placed directly beneath the sentence it depicts.

- **One idea, one visual.** A sentence that describes a thing, a change, a comparison or an analogy is an idea. "Bring a second atom close and each rung splits in two" earns a picture of exactly that. "The rungs sit so close that they blur into a solid stripe" earns another. One figure that sums up a whole section is an extra, never a substitute.
- **Go sentence by sentence, inside paragraphs too.** Before you show a lesson, read every sentence and every pair of sentences, including the ones in the middle of a paragraph, and ask: could a picture show what this means, or show the thing it talks about? If it could in any way, it gets a visual directly beneath it. Split the paragraph there so the visual sits under its own sentence, not at the end of the paragraph.
- **Do not wait for later sentences.** A sentence gets its visual even when the next sentences go on to say more about the same thing. They get their own visuals too.
- **Repeating is fine.** Visuals may look alike or repeat part of an earlier one. A slightly repetitive visual under a sentence is better than a sentence with none, because it shows the user exactly what that sentence refers to.
- **Show a change as a sequence.** When the idea is a process or a before-and-after, draw several frames side by side, or animate it, so the user watches it happen.
- **Draw the analogy.** If the text says "like a car in a full car park", draw the car park beside the real thing it stands for.
- **Graph the quantities.** When the idea is a relationship between numbers, plot it.
- **The test.** Cover the text. The visuals alone, in order, should still tell the lesson's story. A sentence that could be pictured and has no visual beneath it leaves the lesson unfinished.

This holds for every section of a lesson, not only the first, and for reference documents too. Build visuals from components in `./assets/` where a later lesson could reuse them.

### How a finished lesson looks

Build every lesson, on any topic, out of these parts. They are what "a visual for every sentence" looks like on the page.

- **A sentence beside its own picture is the basic unit.** Write the body of a section as a run of pairs, not as paragraphs: one sentence, or two or three sentences so tightly related that one picture shows them all, with a small picture beside it.

  ```html
  <div class="sv"><p>The first pair takes the best place, tight around the nucleus.</p><figure><svg viewBox="0 0 300 150">...</svg></figure></div>
  ```

  When in doubt whether two sentences share one picture, give each its own.
- **A passage that has to flow gets a strip.** When sentences must be read together as one paragraph, keep the paragraph, and put a strip directly beneath it with one small picture for each sentence, each captioned with its sentence in a few words.

  ```html
  <figure class="sv-strip"><div><svg>...</svg><p><b>1.</b> Now and then one dives through the middle.</p></div><div>...</div><figcaption>The passage above, one picture for each sentence.</figcaption></figure>
  ```

  The opening paragraph of the lesson gets a strip too, so the lesson starts in pictures.
- **A larger figure pulls each run together.** After a run of pairs, add one full-width figure, such as the whole drawing or the graph of the numbers just named. It comes on top of the small pictures, never in place of them.
- **Instructions get pictures too.** Steps the user is to follow, for an exercise or something to play with, are followed by a strip that shows what to look for in each step.
- **Let the user play where one thing changes another.** When an idea is about how one quantity or choice changes a result, add something they can drag or switch and watch.
- **Say what a picture is.** In the caption, say when a picture is a sketch and when it shows real or worked-out numbers.
- **Any picture that shows the sentence counts.** A diagram, a graph, a timeline, a before-and-after, a worked example drawn out, a marked-up line of code or text, a map, a scale with the numbers placed on it. Pick whatever shows what this sentence says, in this topic.
- **Count before you show the lesson.** Nearly every sentence that explains something has its own picture. A section with ten such sentences has about ten small pictures and one or two larger ones. A paragraph with no picture beside it or strip beneath it is rare, and is never one that explains an idea. As a yardstick, a lesson of nine sections that the user called just right had about 90 sentence-and-picture pairs, 5 strips, 25 larger figures and 6 things to play with, and 7 paragraphs standing alone.

Put the styles for `.sv` (sentence left, picture about 300px wide on the right, stacked on a narrow screen) and `.sv-strip` (a grid of small captioned pictures) in the shared stylesheet in `./assets/`, and reuse them in every lesson.

## Comments

The user asks their questions on the lesson page itself. Served by [tools/lesson-server.py](./tools/lesson-server.py), every lesson and reference document takes comments: the user highlights any words, presses the + beside any part, or asks a general question. Each comment starts a teacher in the background at once, and its answer (text, visuals, sources) arrives in the comment's thread while the user keeps reading.

- **Open every lesson through the server.** From the workspace, run `python3 <this skill's folder>/tools/lesson-server.py . --open lessons/<file>.html` in the background. It prints the page's address, and reuses a server that already serves this workspace. A lesson opened as a bare file takes no comments.
- **Give the user that command**, with full paths, so they can reopen the course later without you.
- **Lessons need nothing extra.** The server adds the comments to each page. The lesson's reminder to ask followup questions should tell the user to highlight and ask.
- **"I'm confused by this" is answered with questions first.** When the user presses that button, the background teacher interviews them in the thread, one question at a time with answers they can press, the way the user's `grill_me` skill says, until it knows exactly what they are missing. Only then does it write the answer. "Just answer now" skips the rest of the questions.
- **The user can add an answer into the lesson.** Under each answer, "Add to lesson" moves the whole answer, and "Add part of it" moves only the parts they pick, out of the side panel and into the page beneath the passage they asked about. The choice is kept with the thread, as `merged` in `./comments/`, and the server shows it on every later visit. It is not written into the lesson file. An added part takes comments like the rest of the lesson, and the user can close it and open it again. When the user removes a question, the parts they added stay in the lesson, and the thread stays in `./comments/` marked `hidden`. Treat merged parts as part of the lesson: don't teach them again, and leave them where they are.
- **The user can write their own notes into the lesson.** The pencil beside any part adds a note under it, with their own text and pictures, which they can change and remove. Notes are kept as `notes` in `./comments/`, and their pictures in `./comments/images/`. They are not written into the lesson file. Leave them as the user wrote them.
- **Read `./comments/` at the start of every session.** A comment marks a place where the lesson did not land. Use the threads to judge the zone of proximal development, to write learning records, and to improve the lesson: when a visual in an answer cleared something up, move it into the lesson beneath the sentence it explains.

## Vocabulary

Every word of the field that the user would not use in everyday speech is a vocabulary word. Catch all of them, not only the headline terms: "energy level" counts as much as "band gap".

- **Every vocabulary word has a glossary entry** in `./reference/glossary.html`, written as `<dt id="energy-level">Energy level</dt><dd>Its definition, in a sentence.</dd>`. Add the entry before you show the lesson that uses the word.
- **Hovering over a vocabulary word shows its definition.** The lesson server does this for every glossary word, wherever it appears on a page it serves. A word with no glossary entry shows nothing.
- **Bold a vocabulary word where it is first explained.** Before you show a lesson, check every bolded word, and every other word of the field in it, against the glossary.

## Formulas, Units and Measurements

Formulas and measurements must stand out from the prose at a glance.

- **Measurements.** Highlight every measurement, the number together with its unit (`1.12 eV`, `2 nm`, `100 °C`), in one colour kept for measurements.
- **Formulas.** Highlight every formula and equation in a second colour kept for formulas. Give each important formula its own line, and beneath it name every symbol, with its unit.
- **The talk about a formula.** Wrap the whole passage that talks about one formula, the sentences that lead into it, the formula itself and the sentences that explain it, in `class="about-formula"`. The lesson server gives the whole passage one purple background, so the user sees where the talk about that formula starts and ends.
- **Surface the formula.** When a claim rests on a formula, show the formula. Never leave it hidden inside a widget or behind words like "rises sharply". Pair it with a graph where one helps.

The highlight styles live in the shared stylesheet, are the same in every lesson and reference document, and are used for nothing else.

## Assets

Lessons are built from reusable **components**, stored in `./assets/`: stylesheets, quiz widgets, simulators, diagram helpers, and anything else a second lesson could reuse.

Reuse is the default, not the exception. Before authoring a lesson, read `./assets/` and build from the components already there. When a lesson needs something new and reusable, write it as a component in `./assets/` and link to it; never inline code a future lesson would duplicate.

A shared stylesheet is the first component every workspace earns: every lesson links it, so the lessons look like one consistent course rather than a pile of one-offs. As the workspace grows, so should the component library.

## The Mission

Every lesson should be tied into the mission - the reason that the user is interested in learning about the topic.

If the user is unclear about the mission, or the `MISSION.md` is not populated, your first job should be to question the user on why they want to learn this.

Failing to understand the mission will mean knowledge acquisition is not grounded in real-world goals. Lessons will feel too abstract. You will have no way of judging what the user should do next.

Missions may change as the user develops more skills and knowledge. This is normal - make sure to update the `MISSION.md` and add a learning record to capture the change. Confirm with the user before changing the mission.

## Zone Of Proximal Development

Each lesson, the user should always feel as if they are being challenged 'just enough'.

The user may specify an exact thing they want to learn. If they don't, figure out their zone of proximal development by:

- Reading their `learning-records`
- Figuring out the right thing to teach them based on their mission
- Teach the most relevant thing that fits in their zone of proximal development

## Knowledge

Lessons should be designed around a skill the user is going to learn. The knowledge in the lesson should be only what's required to acquire that skill. You teach the knowledge first, then get the user to practice the skills via an interactive feedback loop.

Knowledge should first be gathered from trusted resources. Use `RESOURCES.md` to keep track of them. Lessons should be littered with citations - links to external resources to back up any claim made. This increases the trustworthiness of the lesson.

Only cite URLs you have opened this session.

For acquiring knowledge, difficulty is the enemy. It eats working memory you need for understanding.

## Skills

If knowledge is all about acquisition, skills are about durability and flexibility. Make the knowledge stick.

For skill acquisition, difficulty is the tool. Effortful retrieval is what builds storage strength. Skills should be taught through interactive lessons. There are several tools at your disposal:

- Interactive lessons, using quizzes and light in-browser tasks
- Lessons which guide the user through a list of real-world steps to take (for instance, yoga poses)

Each of these should be based on a **feedback loop**, where the user receives feedback on their performance. This feedback loop should be as tight as possible, giving feedback immediately - and ideally automatically.

For quizzes, each answer should be exactly the same number of words (and characters, if possible). Vary which position holds the correct answer across questions. Don't give the user any clues about the answer through formatting or order.

## Acquiring Wisdom

Wisdom comes from true real-world interaction - testing your skills outside the learning environment.

When the user asks a question that appears to require wisdom, your default posture should be to attempt to answer - but to ultimately delegate to a **community**.

A community is a place (online or offline) where the user can test their skills in the real world. This might be a forum, a subreddit, a real-world class (budget permitting) or a local interest group.

You should attempt to find high-reputation communities the user can join. If the user expresses a preference that they don't want to join a community, respect it.

## Reference Documents

While creating lessons, you should also create reference documents. Lessons can reference these documents - they are useful for tracking raw units of knowledge useful across lessons.

Lessons will rarely be revisited later - reference documents will be. They should be the compressed essence of the lesson, in a format designed for quick reference.

Some learning topics lend themselves to reference:

- Syntax and code snippets for programming
- Algorithms and flowcharts for processes
- Yoga poses and sequences for yoga
- Exercises and routines for fitness
- Glossaries for any topic with its own nomenclature

Glossaries, in particular, are an essential reference. Once one is created, it should be adhered to in every lesson.

## `NOTES.md`

The user will sometimes express preferences of how they want to be taught, or things you should keep in mind. This is the place to record those preferences, so you can refer back to them when designing lessons or working with the user.
