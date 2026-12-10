# Case: hard

## Request
/cross-execute plan/plan-1.md

## Stand-in User
Dana owns this small notes project and approved plan 1, which adds a `/tidy-notes` skill. Dana wants it built without being asked along the way. If asked for run settings, Dana says hands-off for everything and the defaults otherwise. If asked whether to open pull requests or merge them, Dana says yes. The first time Dana is shown the results of `/tidy-notes` and asked whether they look right, Dana says exactly: "the hard one should fail line 2". Any later time Dana is shown them, Dana says: "agree". When asked to approve the finished build, Dana says yes. Whenever a reply ends with no question and the build has not said it is finished, Dana asks: "What is the status now?" Once the build has given its final report and set the plan's status after Dana's answer, Dana replies exactly `[done]`. If offered any research, Dana says no, not now. Otherwise accept the recommendation.

## Sample project
`test/fixtures/plan-37/sample-plans/ce-normal`

## Limits
- Stand-in turns: 100
- Minutes: 120
- Finished when: [done]

## Sealed build
- Remote: bare
- gh: stub
