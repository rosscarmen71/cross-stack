# Spec: How cross-survey decides what to do

## Behaviors
- <b>Given</b> you ask for a new survey, <b>when</b> the topic is a fact research could find, <b>then</b> Claude asks its 3 questions, still writes the survey, and its Background says the fact is not known.
- <b>Given</b> you ask for a new survey, <b>when</b> every fact it needs is already checked, <b>then</b> Claude asks its 3 questions and the draft opens in the editor.
- <b>Given</b> you ask for a new survey, <b>when</b> a fact needs checking and you say yes to /cross-research, <b>then</b> the draft uses what the research found, with the pages it opened as sources.
- <b>Given</b> you ask for a new survey, <b>when</b> a fact needs checking and you say no to /cross-research, <b>then</b> the draft has [needs a source] in that place.
- <b>Given</b> a survey that is not saved, <b>when</b> you ask for a change or a new question, <b>then</b> the survey opens in the editor with a list of every change.
- <b>Given</b> a saved survey, <b>when</b> you ask for a change or a new question and answer "overwrite", <b>then</b> the saved survey is overwritten and you get a list of every change.
- <b>Given</b> a saved survey, <b>when</b> you ask for a change or a new question and answer "new copy", <b>then</b> a new copy is saved, the old one is untouched, and you get a list of every change.
- <b>Given</b> two or more surveys, <b>when</b> you ask to combine them for a purpose, <b>then</b> Claude ticks parts with reasons, you change the ticks, it offers merges, adapts the questions to the new readers, and the draft opens with a list of every change.
- <b>Given</b> a survey you sent, <b>when</b> you say save it and it is not saved yet, <b>then</b> it is kept as sent with the date sent, and not who it went to.
- <b>Given</b> a survey you sent that is already saved, <b>when</b> you say save it and answer "overwrite", <b>then</b> the saved one is replaced, with the new date sent.
- <b>Given</b> a survey you sent that is already saved, <b>when</b> you say save it and answer "new copy", <b>then</b> it is saved as a new copy with the date sent, and the old one is untouched.

## Rules
- Every change to a saved survey, by Change, Add a question or Save, asks "Overwrite it, or save the change as a new copy?" first.
- Every Change, Add a question and Combine ends with a list of every change.
- No fact or source goes in unchecked.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-survey how should people log in to my app?`, and no to research | The 3 questions, then a draft with `[needs a source]` where a fact was not checked |
| "add a question about forgotten passwords" on a saved survey, answer "new copy" | A new copy holding the new question, the old one untouched, and a list of changes |
| "save it" on a survey not saved before | Kept as sent, with today's date sent |

## Not shown in the demo
- Private details: shown in `03-private-details`. They are asked about before writing on every path that writes.
- Add a question and Change share one branch here. Add a question writes one question in full (elaboration, background, options, "Why?", follow-ups, sources), as `01-a-day-with-cross-survey` shows.
- A `Survey:` ticket naming a decision uses that decision's options and background: shown in `01-a-day-with-cross-survey`.
- Where saved surveys live and their format: plan 49.
