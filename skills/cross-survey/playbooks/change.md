# Change

`principle-work-like-a-professional`, read at the start of `SKILL.md`, still holds here.

Opened by step 2 of `SKILL.md` to edit a survey, and by `playbooks/combine.md` for the user's edits once a combined survey is open. Rule 1 of `SKILL.md` uses its step 5 to list what research changed. It follows the six rules of `SKILL.md`, "The Rules Every Job Follows".

## Steps

1. **Find the survey** and read it as it stands (`SKILL.md` step 3, items 2 and 5).
2. **A saved survey** (Rule 6): ask "Overwrite it, or save the change as a new copy?" now, and wait for the answer.
3. **Private details** (Rule 5): when the request brings in a private detail, list it and ask before writing.
4. **Make the change** the user asked for, and only that. What is new or reworded stays fair (Rule 2), fits the readers (Rule 3) and holds only checked facts (Rule 1). When the change adds or removes questions, update how long it takes in the opening (Rule 4). Write the file with a new `STORE_KEY` (`SKILL.md` step 3, item 4): the survey itself when it is not saved or the answer was "overwrite", or the new copy.
5. **Open it** for the user (`SKILL.md` step 3, item 6), and list every change, one line each, then "Nothing else changed.":
   * `Changed:` what, with before and after in short, such as `Changed: Q3 cut from 80 to 35 words.`
   * `Added:` what and where.
   * `Deleted:` what, with its title in quotes.
   * `Left out, as you unticked it:` each item the user unticked in the editor.

   Say whether the saved survey was overwritten or saved as a new copy, and the new copy's name.

## Example

```
You:    make question 3 shorter, and drop question 5
Claude: login is saved (sent 11 Dec). Overwrite it, or save the change as a new copy?
You:    new copy
Claude: Saved as a new copy, login-2, and open in the editor.
        Changed: Q3 cut from 80 to 35 words.
        Deleted: Q5 "Codes sent by text message".
        Nothing else changed.
```
