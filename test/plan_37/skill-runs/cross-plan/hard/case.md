# Case: hard

## Request
/cross-plan two changes: /grill-what should stop asking how the work should be done, and /cross-plan should show every question /grill-what asks with its recommended answer in bold, so I can say yes quickly

## Stand-in User
Sam maintains this repo of Claude Code skills. If asked what "asking how" means, Sam says: questions about which files, tools or steps to use. If asked where the bold answers show, Sam says: in the chat, whenever `/cross-plan` passes on a question from `/grill-what`. If asked whether either change is a rule that must always hold, Sam says no. If offered demos, Sam takes the recommended one and then says "enough". If asked to approve a demo, a Task, the breakdown or the permissions, Sam says yes. If offered any research, Sam says no, not now. When asked whether to approve the whole plan, Sam replies exactly `[done]`. Otherwise accept the recommendation.

## Sample project
this project at the commit being tested

## Limits
- Stand-in turns: 60
- Minutes: 120
