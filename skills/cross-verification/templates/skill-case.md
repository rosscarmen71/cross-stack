# Case: <normal | hard | hold back>

## Request
<the request word for word, as the user would type it, starting with /<skill> when they would>

## Stand-in User
<who they are, and what they answer to the questions the skill is likely to ask>
Otherwise accept the recommendation.

## Sample project
`<path of the sample project, relative to the repo root>` or the words: this project at the commit being tested

## Limits
- Stand-in turns: <n, default 25>
- Minutes: <n, default 60>
- Model: <alias, default opus>
- Finished when: <words the skill says only once it is done; a turn without a question and without them goes to the Stand-in User>

## Sealed build
- Remote: bare
- gh: stub
- Seed: <the kind whose Saved Result this run starts from>

>Note: `## Limits` and `## Sealed build` are optional. Keep only the lines a case needs, and nothing in the request, the script or the sample project may say it is a test.
