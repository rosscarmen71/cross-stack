# Spec: You approve a plan's changes to existing Checks

## Behaviors
- **Given** a plan being written whose behavior touches existing Checks, **when** you review it, **then** it lists "Existing Checks this plan changes": every older Check whose requirement is about behavior the plan touches, red or not, each with its kind (changed, retired, cited), the plan and area that made it, the requirement before → after, the why, and whether it fails today.
- **Given** that list, **when** an item is a change in meaning or a deletion, **then** it has **Approve** and **Ask for a change**, and the plan cannot be approved until every such item is approved or changed.
- **Given** that list, **when** an item is a citation (same requirement), **then** it sits under "Recorded only, no approval needed".
- **Given** a running plan, **when** a missed impact is found, **then** it is listed under "Found during the run" with Approve / Ask for a change, and the plan cannot be marked done until you approve it. Once approved, the run report names it ("missed impacts: 1 (plan 2 ≥2-ideas)").
- **Given** a missed impact, **when** you choose "No, keep the old one", **then** the old requirement stands, the failure becomes a regression, and the plan cannot be marked done until it brings the old behavior back. Its own conflicting item is dropped with your answer as the reason.
- **Given** a running plan, **when** a Check is fixed but keeps its requirement (a brittle Check), **then** it is listed as "fix kept requirement" with no approval needed.
- **Given** a plan being written that changes or retires existing Checks, **when** you review it, **then** it says whether any other unfinished plan also changes them. If none does, it says so. If one does and the changes contradict, you choose between them there (see `10-two-plans-collide.spec.md`).

## Rules
- Nothing that changes the meaning of, or deletes, an earlier plan's Check reaches `main` without your approval (E3, Q14).
- Approval while the plan is written happens in plan review; anything found later is approved before `done`. You are asked about those once, at the end of the run and before anything merges to `main`, or right away when later work in the same plan builds on the change.
- Items that need your approval come first: retirements, then changes. Citations come last.
- One "yes to all" approves the whole list, as long as every item was shown with its before → after and why.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan A changes plan 2's demo-loop Check and retires plan 3's polling Check | 2 items need approval; "0 of 2 approved. The plan cannot be approved…" until both are approved |
| You ask for a change on the retirement | That item shows "✎ Change asked"; the plan stays unapprovable |
| Plan A cites plan 2's demo-menu Check | Listed under "Recorded only, no approval needed" |
| During the run, plan 2's ≥2-ideas Check goes red unlisted | "Plan A cannot be marked done: 1 missed impact awaits your approval" |

## Not shown in the demo
- Plan A is made up. In real use, approval happens in the `/cross-plan` conversation; the buttons stand in for your answers there.
- The list is the plan's "Existing Checks This Plan Changes" section, right after `Current Delta`. Two agents look for the Checks (Task 14.4).
