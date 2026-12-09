# Spec: When does it speak up about what a professional would do?

## Behaviors
- **Given** a chat in which the user typed no skill, **when** the agent works, **then** it does not read the principle.
- **Given** a skill or an agent a skill started, **when** the job is tiny, such as a typo, **then** it just does it and says nothing about professionals.
- **Given** a skill working on a job that is not tiny, **when** a professional would do nothing the request doesn't ask for, **then** it works to that standard and says nothing extra.
- **Given** a skill working on a job that is not tiny, **when** the request can't really work without something it doesn't ask for, such as a guard on a delete step, **then** it does it and says why.
- **Given** an agent working alone, as in a hands-off build, **when** a professional would add an extra, **then** the extra goes in its report and is not built.
- **Given** the user in the chat, **when** a professional would add an extra and the user says yes when asked, **then** it adds it.
- **Given** the user in the chat says no to an extra, **when** the damage of leaving it out can be undone, **then** it drops it and does not bring it up again.
- **Given** the user in the chat says no to an extra whose absence can't be undone, **when** it pushes one more time and the user changes their mind, **then** it adds it.
- **Given** the user in the chat says no to an extra whose absence can't be undone, **when** it pushes one more time and the user still says no, **then** it drops it for good.

## Rules
- "Tiny" and "extra" are judged by the agent. The live runs in demo 1 test the typo and the undo bin.
- The same flow holds for every skill and for every agent a skill starts.

## Not shown in the demo
- How it knows what a professional would do. That is demo 4.
- `/cross-design` pushes back only once, even when the damage can't be undone. Its own plan keeps that rule.
