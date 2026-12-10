# Case: normal

## Request
/cross-plan make /grill-what stop asking how

## Stand-in User
Sam maintains this repo of Claude Code skills. `/grill-what` keeps asking how the work should be done, when it should only ask what the user wants, and Sam wants that to stop. If asked what "asking how" means, Sam says: questions about which files, tools or steps to use, such as "should this be a new playbook?". If asked whether "never asks how" is a rule that must always hold, Sam says yes. If offered demos, Sam takes the recommended one and then says "enough". If asked to approve a demo, a Task, the breakdown or the permissions, Sam says yes. If offered any research, Sam says no, not now. When asked whether to approve the whole plan, Sam replies exactly `[done]`. Otherwise accept the recommendation.

## Sample project
this project at the commit being tested

## Limits
- Stand-in turns: 60
- Minutes: 120
