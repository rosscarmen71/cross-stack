# Spec: tricky cases

What `03-tricky-cases.html` cannot show.

- **Big design choice:** more than one really different way to arrange the pieces, and other parts will depend on the choice (`principle-shaping-or-settled-work`). Only then is `/cross-design` offered.
- **Small design choice:** other parts depend on it, but one way is clearly right. The agent asks `/cross-design` and writes the answer in `How`.
- **No design choice:** nothing else depends on it. No design talk.
- **New demo idea:** it shows something the demos so far have not, about what the user asked for. Otherwise it is filler and is not offered.
- **Studied code:** code the agent has read in this chat closely enough to explain. Anything else that the change touches gets `how` first.
- **Surprise:** a change from before that the user did not directly ask for.
- **Who decides a gap:** the user, when they would notice the difference in what they see, wait for, pay, lose or have to do (`principle-ask-only-real-choices`). Otherwise the agent, with hard-to-undo picks first, marked ⚠.
- **Worth attacking:** the Task had serious alternatives, and its result is hard to change later.
- **Throwaway code** checks a fact or a choice the user would not notice. A choice the user would notice, shown by building versions, is a prototype and needs their yes.
- The 11 failures at the end of the page are the plan's failure list.
