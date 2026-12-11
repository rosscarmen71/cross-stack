# Combine

`principle-work-like-a-professional`, read at the start of `SKILL.md`, still holds here.

Opened by step 2 of `SKILL.md` to build one new survey from parts of two or more. It follows the six rules of `SKILL.md`, "The Rules Every Job Follows". It works from surveys as written to send out, never from filled-in replies.

It runs in four steps, in this order: pick, mesh, adapt, edit.

## Steps

1. **Find the surveys** and read each as it stands (`SKILL.md` step 3, items 2 and 5). Note the purpose: who the new survey is for and what the user will decide from it. When the request does not say, ask, in one question.
2. **Pick.** List each survey with its parts: the opening, each text page and each question. Tick the parts you would take for the purpose, and give one short reason for each tick and for each part left out. The user changes the ticks, or names parts themselves, such as "take login Q3 too". Wait for their answer.
3. **Mesh.** Where two picked questions overlap, offer to merge them, with the merged wording, such as: "Login Q1 and gym Q1 both ask how you log in today. Merge them into 'How do you log in to the gym app today?', or keep one?" Where two ask the same thing, ask which to keep. The user may also name merges themselves, such as "merge Q2 and Q5". Wait for their answer.
4. **Private details** (Rule 5): before writing, list every private detail the new survey would carry and ask yes or no for each, including details the old surveys held. The new survey goes to new readers, so a yes given for an old one does not count.
5. **Adapt.** Without being asked, rewrite the picked questions for the new readers (Rule 3) and the new purpose, keeping each fair (Rule 2) and each fact checked (Rule 1). Write one opening for the new survey, saying how long it takes (Rule 4).
6. **Write it as a new survey** with its own name (`SKILL.md` step 3, item 3). The surveys it came from are not changed, so Rule 6 asks nothing here.
7. **Open it** for the user (`SKILL.md` step 3, item 6), and list every change from the parts as they were, in the form of `playbooks/change.md` step 5: each part taken and where from, each merge, each rewording for the new readers, then "Nothing else changed."
8. **Edit.** The user adds, deletes or changes parts the same way as with Change: each request runs `playbooks/change.md`.

## Example

```
You:    combine gym prices and login, for gym members about logging in to the gym app
Claude: gym prices: [x] Opening (it already speaks to members)
                    [x] Q1 How you get into the gym app (it is about logging in)
                    [ ] Q2 Price (about cost, not logging in)
        login:      [x] Q1 How you log in now (the heart of the purpose)
                    [x] Q2 Passkeys (the decision you're making)
                    [ ] Q3 Remember me (not asked for)
        Change the ticks, or name parts yourself.
You:    take login Q3 too
Claude: Login Q1 and gym Q1 both ask how you log in today. Merge them into
        "How do you log in to the gym app today?", or keep one?
You:    merge
Claude: Your combined survey, gym-login, is open in the editor.
        Taken: the opening from gym prices; Q2 Passkeys and Q3 Remember me from login.
        Merged: login Q1 and gym Q1 into Q1 "How do you log in to the gym app today?".
        Changed for gym members: Q2 "your app" now reads "the gym app".
        Nothing else changed.
```
