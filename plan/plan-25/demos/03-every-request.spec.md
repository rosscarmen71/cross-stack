# Spec: What /cross-design does with each request

## Behaviors
- **Given** the user types /cross-design, **when** the request is not a design question (a bug, how a screen looks, a plan step), **then** it says so, names what fits better, and does nothing else.
- **Given** the user asks for something new, **when** it is a design question, **then** it shows 2 or 3 really different designs (or 1 if only one is good), recommended first, and ends with the agreed picture plus a story of using it.
- **Given** the user asks about what exists, **when** they name a part, **then** it looks at that part and opens a temporary page with at most 5 improvements, most important first, or says nothing is wrong.
- **Given** the user asks about what exists, **when** they name no part, **then** it looks everywhere, mostly at the parts changed most often, and opens a temporary page with at most 5 improvements, most important first, or says nothing is wrong.
- **Given** the user asks one design question, **when** it answers, **then** it shows 2 to 4 clearly different choices (or 1 if only one is good), recommended first, and ends with the agreed picture plus a story of using it.
- **Given** an agent that plans or builds meets a choice, **when** the plan already decides it or nothing else depends on it, **then** it does not ask /cross-design.
- **Given** an agent asks /cross-design about a choice the plan left open, **when** the answer gives the user what they approved, **then** it carries on and the choice is shown in the plan or the report.
- **Given** an agent asks /cross-design about a choice the plan left open, **when** the answer would give the user something different from what they approved, **then** the user is asked: right away when hands-on, first thing in the report when hands-off.
- **Given** /cross-critique finds a problem, **when** it is a plain bug, **then** it does not ask /cross-design.
- **Given** /cross-critique asks /cross-design about an organization question, **when** /cross-design says it is fine, **then** no ticket is made.
- **Given** /cross-critique asks /cross-design about an organization question, **when** it is really a problem, **then** the ticket gives one better way.

## Rules
- Every request lands on exactly one of the 11 outcomes in the tree.
- It never changes the project's code, on any path.
- It saves nothing of its own on any path; the temporary page is not in the project.
- On every path where the user agrees on a design and there is something to build, it offers `/cross-plan` in the same chat.

## Examples
| Input | Expected output |
|-------|-----------------|
| You: `/cross-design the shopping list shows eggs twice` | Says it is a bug, names what fits, does nothing else |
| You: `/cross-design I want a skill that attacks my code` | 2 or 3 designs, recommended first, then picture + story |
| You: `/cross-design is skills/cross-plan a mess?` | Looks at that folder only; temporary page |
| You: `/cross-design is this repo a mess?` | Looks everywhere, most weight on `skills/cross-execute` and `skills/cross-plan`; temporary page |
| You: `/cross-design one skill or two?` | 2 to 4 choices, recommended first |
| Builder: plan says delete rules go in `keep.py` | Does not ask |
| Builder: plan is silent on where delete rules go | Asks, gets one answer, carries on; report lists it |
| /cross-critique: a crash on empty input | Does not ask |
| /cross-critique: units worked out in 6 files | Asks; ticket with one better way |

## Not shown in the demo
- The push back once, turning down every design, and the offer of `/cross-plan`: shown in demo 01.
- What the temporary page looks like: demo 02.
- How the build decides "major" and what it does next: that belongs to Plan: Builds that solve problems.
