# Spec: /cross-plan today and after

What `01-today-and-after.html` cannot show.

- **Every interview inside `/cross-plan`** follows `principle-ask-only-real-choices` (plan 26): 2 to 4 good, clearly different options, never more than 5, one recommended with why, and with one good answer it says so and asks. The demo menu and the new demo ideas follow the same rule: 1 to 4 good ideas, never filler.
- **The demos end only on the user's explicit "enough"**, as today. When there is no idea that would show something new, `/cross-plan` says so and asks "Another anyway, or enough?".
- **`/cross-design` offer:** made as soon as a big design choice (more than one really different way, and other parts depend on it) shows up, usually between the approved demos and the how questions, also later (for example in step 4.4). On yes, `/cross-design` runs in the same chat, and its code-level sketch becomes the starting point of the how. Nothing the session settled is asked again. On no, the how questions work it out, with good organization leading. A small design choice with one clear answer is asked of `/cross-design` by the agent, and the answer is written in the plan's How. A request with no design choice gets no design talk.
- **`how`** runs before step 2 (the delta) for any code the change touches that the agent has not studied in this chat. Skipped for code it already knows.
- **Throwaway code** lives in the system's temp folder, never in the project, and is deleted when the check is done. It checks facts, or decides choices the user would not notice. Choices the user would notice stay theirs, and a prototype still needs their yes.
- **Gaps:** the how questions cannot end while an item of the current delta has no decision. The table of gaps, decisions and who decided is shown before the user's yes, hard-to-undo picks first, marked ⚠.
- **What changes from before:** a new plan section. Each item says what works today and what works after. Changes the user did not directly ask for are marked ⚠ and go first. Approving the plan approves the list. A Check that already proves what the plan asks for is reused.
- **Task list (step 4.3):** shows, for each Task, what the user can do after it, what it waits for, and an optional "Worth attacking" line. File scopes stay in the plan's road map, for agents. Each Task is narrow but complete and ends with something to use or see; the first is the smallest version that works; bigger tidying the user agreed to is its own Task, first.
- **Sub-plans:** the agent the user talked to writes every one itself, with no helpers drafting.
- **No attackers on the plan, and no fresh reader before approval.**
