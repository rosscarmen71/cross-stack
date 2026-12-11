# Generate

`principle-work-like-a-professional`, read at the start of `SKILL.md`, still holds here.

Opened by step 2 of `SKILL.md` for a new survey. It follows the six rules of `SKILL.md`, "The Rules Every Job Follows", and makes its file as `SKILL.md` step 3 says.

## Steps

1. **Ask three things first,** in one message, and write nothing until they are answered:
   1. Who will answer?
   2. What will you decide from their answers?
   3. How long can it take them?

   Fill in what the request, the `Survey:` ticket or the named plan already says, and ask only what is left, such as "From the ticket: your app's users, to decide whether to add passkeys. How long can it take them?". The three are never skipped: each is either answered by the user or read from where the survey came from.
2. **Gather the content.**
   * **From a stuck decision** (a `Survey:` ticket that names one, or a plan the user names): that decision's options become the options to tick of its question, each in the decision's own words made fit for the readers (Rule 3), with `Other / it depends: ______` last. Its background becomes the question's Background.
   * **From a topic:** work out the questions the user needs answered to make the decision of item 1.2. Each question has a title, an elaboration saying exactly what it asks, a Background with what is known so far and why the choice matters, options to tick, "Why?", any follow-ups, and its sources.
   * **A topic that is really a fact** that research could find, such as "what is the most common way to log in?": still write the survey. Its Background says the fact is not known, such as "Nobody knows this for sure yet; that's why I'm asking." The user can change it.
   * **Facts:** only checked ones (Rule 1). A fact you can check with one or two trusted pages, open them yourself. Any other fact gets `[needs a source]` in its place.
3. **Private details** (Rule 5): before writing anything, list every private detail in what the user gave and ask yes or no for each.
4. **Write the survey.** Make the file as `SKILL.md` step 3 says. Fill in the `SURVEY CONTENT` block:
   * `subject`: `Survey: <what you are asking about>`.
   * the opening, saying who the user is in their own words or `[your name]`, why they are writing, and how long it takes (Rule 4);
   * how to answer, the project in short, then the parts and their questions, "Anything else?", "About you (optional)" and the sign-off, as the template lays them out;
   * every question fair (Rule 2) and in words for the readers (Rule 3);
   * `OPTIONS` for a question only when a second wording or a picture would really help the user choose.

   Leave `Hi [name]` and `[your name]` as they are unless the user gave them and said yes to them under Rule 5.
5. **Open it** for the user (`SKILL.md` step 3, item 6).
6. **Reply** in a few lines: the survey is open in the editor, how many questions it has and how long it takes, as the opening says. When a fact is `[needs a source]`, end with the `/cross-research` offer of Rule 1, such as: "One question needs a fact I couldn't check: want me to open /cross-research on how many phones support passkeys? It looks it up in the background and gives the pages it opened as sources. (yes/no)"

## Example

```
You:    /cross-survey how should people log in to my app?
Claude: Three things first:
        1. Who will answer?
        2. What will you decide from their answers?
        3. How long can it take them?
You:    people who use my app · whether to add passkeys · whatever it needs
Claude: Your survey is open in the editor. It has 6 questions and takes about
        12 minutes, and the opening says so. One question needs a fact I couldn't
        check: want me to open /cross-research on how many phones support
        passkeys? It looks it up in the background and gives the pages it opened
        as sources. (yes/no)
```
