# Research: how Matt Pocock's Wayfinder works in practice

Researched 2026-12-03 for plan 12 (Create the cross-map skill). It covers what the videos and docs add beyond `skills/third-party/matt_pocock/wayfinder/SKILL.md`, which matches upstream `mattpocock/skills/skills/engineering/wayfinder/SKILL.md` apart from a trailing newline.

**Caveat on quotes:** the video transcript is machine-generated (sozai.app) and has errors such as "Wfinder", "Wavefinder" and "detonation was a speck" ("destination was a spec"). Check a quote against the video before reusing it.

## 1. The videos

- **Main video:** "/wayfinder: Nothing is too big to plan anymore", Matt Pocock, 2026-07-30, 15:09. https://www.youtube.com/watch?v=F3lL98Pj90o
  - Chapters: 0:00 Problems with existing planning tools · 2:10 How Wayfinder maps work · 4:30 Tracking decisions in your issue tracker · 5:39 Setting up and working through maps · 7:40 Ticket types and blocking relationships · 9:44 Creating specs and tickets from maps · 11:38 When to use Wayfinder.
  - Transcript: https://sozai.app/transcript/wayfinder-nothing-too-big-plan/
- **Live demo:** "LIVE: The /wayfinder Demo", 2026-07-13, about 75 minutes. https://www.youtube.com/watch?v=251hsWgoTPM (no transcript found, so nothing below comes from it)
- **Launch video:** "New Skills! v1.1 brings /wayfinder, /research, /implement, /to-spec, /to-tickets", 2026-07-08. https://www.youtube.com/watch?v=A8mokin_YOs (chapters "7:52 Introducing Wayfinder for large plans" and "11:21 Supporting skills: research and prototype"; no transcript)
- **Interview:** Latent Space, "The /wayfinder Skill: Navigating the 'Fog of War' of Planning". https://latent.space/p/wayfinder-skill

## 2. How he uses it end to end

```
/wayfinder "loose idea"
   └─► grill a little ─► create map + ~7 tickets (only ~3 takeable now)
        │
        ▼  one fresh session per ticket: /wayfinder <map> <ticket>
   resolve ─► short write-back on the map ─► frontier moves ─► new tickets
        │
        ▼
   map done ─► /to-spec (spec links back to each decision ticket)
            ─► /to-tickets ─► implement ─► code review
```

- **Charting** (transcript): his example was a Cmd-K command palette for his course video manager app. The agent explored the repo and grilled him: "It first asked me what done looks like, whether I wanted a spec, and it recommended a spec." After "a few initial questions" it created the map: "we kicked off with seven tickets immediately. However, only three of those tickets were takable right now."
- **Sessions** (transcript): "Each ticket requires its own individual session with the agent." Both modes use the same command: "You do an initial wayfinder prompt just to chart the map … And then for each ticket, you say [wayfinder] with the ticket URL."
- **Picking the next ticket** (transcript): he names the ticket himself, sometimes through a handoff skill that "automatically wrote me a prompt and spawned a [Claude] sub-agent", which is "essentially … just calling the Wayfinder skill on this map and on the specific ticket."
- **Size** (transcript): one map had 12 sub-issues. Another reached "14 out of 17 done" while "we've still not built the skill that this whole map is built around", and once it exists "we actually need to revisit some other stuff". The loop: "I've resolved that ticket. Let's see how this opens up new tickets. What has the frontier moved to?"
- **Write-back** (transcript): a ticket is resolved "with a discussion", and "a small version of that also gets written in the map."
- **Parallel sessions:** the video says only "it even allows you to plan in parallel." The repo doc (https://github.com/mattpocock/skills/blob/main/docs/engineering/wayfinder.md) adds: "In practice, one ticket at a time is the safer default", because two grilling sessions can ask you the same question "because the sessions share no context", and "review the dependency graph yourself first."
- **After the destination** (transcript):
  - "the wayfinder map is probably a little bit too dense to create a spec … I literally just called to spec on the wayfinder map". The first draft "was actually too large for GitHub's character limit".
  - Then to-spec, to-tickets, implementing each ticket, and "running code review at the end."
  - Wayfinder "fits in just in exactly the same place that grill with docs does".
  - The spec "all link[s] back to the original decision tickets", so the agent can "go and view the primary source", which fixes grill-with-docs, where "the spec is always just a summary of what was actually said in the meeting."
  - "I close the issue containing the spec and the spec is gone."
  - "Whether you want it to create a spec that you then run through an AFK agent, which is what I do, or if you just want it to implement the work for you in tasks, then it totally can."
- **Why to-spec is still needed** (repo doc): "Wayfinder's tickets are decision tickets … What is left is a map full of linked decisions, which is not a build plan."

## 3. Why he designed it this way, and what goes wrong

- **Problem** (transcript): earlier tools were "too constrained, too tied to a single session … I was kind of constraining the stuff I was building to fit AI." "Some work is bigger than what you can fit into the context window and especially the smart zone." Mid-grill "you reach a question that you can't answer or you just find yourself lost in fog".
- **Origin** (Latent Space): he found "the planning stage really onerous" when running agents AFK and wanted an orchestrator that handles "the planning sessions for you". He designed around information flow: each child session gets a brief view of the whole project plus its own task, hence one map plus one ticket. He uses consistent "leading words" (map, fog of war) to keep the agent oriented.
- **Against waterfall** (transcript): "The prototypes are the way that you prevent it from becoming waterfall."
- **When not to use it** (transcript): "If you kind of already know the way to your destination, then there's no need to use [Wayfinder]."
- **Non-code uses** (transcript, Latent Space): planning courses, rebuilding his website, a garden office.
- **Known problems** (repo doc):

| Problem | Example |
|---|---|
| Agents write production code mid-map | An agent wrote "this map carries execution" in the Notes, and later sessions read it as permission to build. The most-reported failure. |
| Too many tickets up front | One user charted 27; by the 13th the rest no longer made sense. Fixes: a bounded destination, and "prototypemaxxing, not planmaxxing". |
| Grilling fatigue | Questions run to three paragraphs. |
| Prototype tickets | An agent built 3 UI variants, picked one itself and closed the ticket. |
| Wrong closed decisions | No official process to reopen; the agent designs around a bad decision rather than challenge it. |
| Trackers without native blocking | Need closer supervision. |

## 4. Ticket types as he demonstrates them

- **Research:** the agent "usually kicks it off immediately. So you don't actually need to watch it. It does it in a sub agent and then reports back." (transcript) No human in the reading; the research skill writes a cited Markdown file and "you still make the decision." Each research ticket gets a subagent in parallel on a `research/<name>` branch; deleting those branches breaks the ticket's pointers, and a known bug can spawn duplicate background agents (one run cost about 450k tokens). (https://www.aihero.dev/skills-research.md)
- **Prototype:** "so unbelievably invaluable" (transcript); reuses his prototype skill (video "Don't waste time on specs: /prototype instead", seen only in search results). It makes UI variants switched by `?variant=` or a floating bar, or one HTML file for logic and state. Prototype code is throwaway on a `prototype/<name>` branch that "never merges into main". (https://www.aihero.dev/skills-prototype.md)
- **Grilling:** "where you need a discussion over maybe an implementation detail" (transcript). Resolved by grilling plus domain-modeling "in a fresh session" (repo doc).
- **Task:** "things that need to be done in the real world, stuff that the agent can't quite do itself or possibly sometimes the stuff agent can do itself but is scheduled behind other work", such as setting up configuration or running an errand (transcript). The repo doc says this type "goes wrong most often", because agents read it as an implementation step. His "scheduled behind other work" wording is looser than SKILL.md's "unblocks a decision" rule (inferred).

## 5. Related skills and tracker setup

- **v1.1 names:** the flow skills are now `/to-spec` and `/to-tickets` (v1.1 video description). That they replaced to-prd and to-issues is inferred. `decision-mapping` was renamed `wayfinder` in v1.1 (repo doc).
- **Where it fits** (repo doc, https://github.com/mattpocock/skills README): wayfinder → `/to-spec #<map>` → to-tickets → implement → code-review. grill-me and grill-with-docs are for single-session planning: "The split is session count." handoff moves work "into a map from a conversation that grew too big, and out of a map when a side quest appears". ask-matt routes between skills.
- **Setup** (https://www.aihero.dev/skills-setup-matt-pocock-skills.md): setup-matt-pocock-skills writes `docs/agents/issue-tracker.md` with a "Wayfinding operations" section and points to it from CLAUDE.md/AGENTS.md. On GitHub the `wayfinder:*` labels must be created first.
- **GitHub template** (`issue-tracker-github.md`): the map is an issue labelled `wayfinder:map`, tickets are native sub-issues, blocking uses native dependencies with a `Blocked by: #n` fallback. The frontier is the open, unassigned, unblocked sub-issues "in map order; the first wins", queried through the sub-issues API because `gh issue list` stops at 30. Claiming is `gh issue edit <n> --add-assignee @me`, "the session's first write". Resolving is comment, close, pointer line on the map.
- **Local markdown template** (`issue-tracker-local.md`): map at `.scratch/<effort>/map.md`, tickets at `.scratch/<effort>/issues/NN-<slug>.md`, each with `Type:`, `Status: claimed/resolved` and `Blocked by: NN` lines and an `## Answer` section. The frontier is the lowest-numbered open, unblocked, unclaimed file.
- **Tracker choice:** GitHub has the best support; his video uses it ("my skills are issue tracker agnostic … Linear … Jira"). The repo doc advises against local markdown because repo files "persist by accident", though open-source maintainers use it anyway.

## Not found

- Transcripts of the live demo and the v1.1 video.
- Any X/Twitter posts.

## Sources read

- https://latent.space/p/wayfinder-skill
- https://www.aihero.dev/skills-wayfinder.md
- https://www.aihero.dev/skills-research.md
- https://www.aihero.dev/skills-prototype.md
- https://www.aihero.dev/skills-setup-matt-pocock-skills.md
- https://www.youtube.com/watch?v=F3lL98Pj90o, https://www.youtube.com/watch?v=251hsWgoTPM, https://www.youtube.com/watch?v=A8mokin_YOs (page metadata and descriptions only)
- https://sozai.app/transcript/wayfinder-nothing-too-big-plan/
- https://brycewatson.com/research/wayfinder/ (secondary notes)
- https://github.com/mattpocock/skills (README), and through `gh`: `skills/engineering/wayfinder/SKILL.md`, `docs/engineering/wayfinder.md`, `skills/engineering/setup-matt-pocock-skills/issue-tracker-github.md`, `skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md`, `.changeset/wayfinder-frontier-sub-issues.md`
