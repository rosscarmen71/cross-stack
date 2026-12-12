# Spec: Private details in a survey

## Behaviors
- <b>Given</b> you ask for a survey, a change, a new question or a combine, <b>when</b> nothing you said is private, <b>then</b> Claude writes it with no question about privacy.
- <b>Given</b> what you said holds a private detail (a real person who could be found, money, someone else's business, your own life), <b>when</b> you say yes to that detail in Claude's list, <b>then</b> it is kept in the survey.
- <b>Given</b> what you said holds a private detail, <b>when</b> you say no to it in Claude's list, or give no yes, <b>then</b> it is written as [left out: private].

## Rules
- The list comes before anything is written, and holds every private detail at once.
- A detail without a clear yes is left out.

## Examples
| Input | Expected output |
|-------|-----------------|
| "Anna Berg (0412 555 019) runs it", answered no | `[left out: private]` in its place |
| "the gym pays $4,000 a month", answered yes | Kept in the survey as said |

## Not shown in the demo
- n/a beyond the tree: this check runs the same way for Generate, Change, Add a question and Combine.
