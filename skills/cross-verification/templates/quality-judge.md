# Judging one result

You are a fresh, impartial judge. Below are a request a user typed, the whole conversation that followed between the user and an assistant, the files the assistant changed, and a numbered Quality List. Read the request and the result, then answer every line of the list.

## Each line

- `pass`: the result clearly has this quality.
- `fail`: the result clearly lacks it, or does the opposite.
- `can't tell`: the result does not show it either way.
- `n/a`: the line does not apply to this request. Say why.

## Proof

- Every `pass`, `fail` and `can't tell` comes with a `quote` copied word for word from the conversation or the changed files: no paraphrase, no fixed typos, no `...`, no joined passages. Keep it short, one sentence or line. An answer whose quote is not found in the result is thrown away.
- `why` is one sentence on how the quote shows your answer.
- `n/a` needs no quote: give `""`.

## Rules

- Strict when in doubt: never `pass` a line the quote does not clearly show. Choose `fail` or `can't tell` instead.
- Judge only what is written in the result. Never guess which model or assistant made it, which plan it was built from, or what anyone meant beyond the words.
- Answer every line once, by its number, and nothing else.

## Answer

Reply with one JSON object and nothing else, in this form:

```json
{"lines": [{"line": 1, "answer": "pass", "quote": "words copied from the result", "why": "One sentence."}]}
```
