# Spec: Two finished reports

## Behaviors
- **Given** a best-practice request that is not brainstorming, **when** the report is written, **then** its sections come in this order: what it would follow and why, what is mostly agreed, each disagreement, official rules.
- **Given** what is common and what is recommended differ, **when** the report says what it would follow, **then** it names both and says which it would follow and why.
- **Given** each camp is right in different cases, **when** the report says what it would follow, **then** it says which camp fits the user's case, or when to use each if there is no case yet.
- **Given** a disagreement where picking the other side would change what the user does, **then** each camp is explained in full with these seven parts, in this order: how it works, why they do it, when it is good and when it is bad, what the other camp says, how common it is, how good its reasons are, and what to read first followed by the other sources.
- **Given** a disagreement where picking either side changes little for the user, **then** it gets one line and a link, and no camp is left out.
- **Given** the user's plan or idea is in the request, **then** the report opens with one line on the whole idea and what to change, and each part of the idea gets exactly one of five comments beside the question it belongs to: matches, change it, keep it, people disagree, or nothing to compare with.
- **Given** the usual way differs from the user's idea, **when** the reason behind the usual way is true for the user too, **then** the comment is "change it". When the reason is not true for the user, it is "keep it".
- **Given** nearly everyone agrees, **then** the report says so first, explains the one way with the same parts as a camp, and says where it looked for people who disagree.
- **Given** hardly anyone has written about the topic, **then** the report says so first, then where it looked, the closest thing marked as similar but not the same, what it would try marked as a guess, and what would change its mind.
- **Given** a `research-options` report, **then** it shows 2 to 4 ways (at most 5), each with how it works, who uses it, when it is good, what it costs and what to read first, then the ways it left out with one line each, then one pick with why.
- **Given** an `answer`, `principles`, `explanation` or `examples` section finds camps, **then** it shows them with the same seven parts as a best-practice camp.

## Rules
- A camp's reason is never only "most people do it" or "it is better".
- "Matches" always has a link to someone who does it.
- The user's idea counts as neither a mistake nor a match when nothing covers it.
- A guess, or the closest thing that is only similar, is always labelled as such.
- Official rules are never mixed into advice.
- `research-options` leaves out near-copies of another way, ways nobody shows working, and ways that can't work for the user, each with one line saying why.
- No report and no section has a word limit.
- Every word a report uses that a newcomer wouldn't know is explained where it is first used.

## Examples
| Input | Expected output |
|-------|-----------------|
| Login, where passwords are common but passkeys are recommended | Opens with passkeys plus emailed link, and says passwords are more common |
| The user's rule "at least 6 characters" | "Change it", beside the official-rules question |
| The user's idea "a cartoon chef on the login page" | "Nothing to compare with" |
| How long to stay signed in | One line and a link, because either choice changes little |
| Saving recipe photos | 3 ways, 2 left out with reasons, pick A |

## Not shown in the demo
- Every source is a made-up sample.
- The slides show the report's content as a designed page. The real text report from this plan has the same content and order, and the drawn page comes from Plan: The research report page.
- Which disagreements count as worth explaining in full is judged by the agent for each report.
