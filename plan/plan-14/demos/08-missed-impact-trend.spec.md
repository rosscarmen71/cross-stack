# Spec: You can see whether plans find the Checks they touch

## Behaviors
- **Given** several done plans, **when** you open the missed-impact trend, **then** a bar per plan shows how many missed impacts its run found, in plan order.
- **Given** the trend, **when** you hover a plan's bar, **then** it shows the plan, its done date, the missed impacts, how many changes were listed up front, and which Checks were missed.
- **Given** the trend, **when** you read the top, **then** three numbers show: missed impacts in the last 3 plans, in the 3 plans before, and the share of all changes to older Checks that were missed rather than listed.
- **Given** the trend, **when** you click "Show table", **then** the same data shows as a table.

## Rules
- The numbers come from the run reports and final records (tree 02: "counted and named in the run report"; tree 03 / Q33: "Missed impacts" line). Nothing is entered by hand.
- The chart starts with the first plan run under the new rules. Older plans show "not recorded", never 0.
- With fewer than 6 plans, only the numbers that can be worked out are shown.
- A missed impact counts once, for the plan whose run found it.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plans A–F with 1, 3, 2, 1, 0, 0 missed impacts and 2, 1, 4, 2, 3, 1 listed | Last 3 plans: 1 · 3 plans before: 6 · 7 of 20 changes missed = 35% |

## Not shown in the demo
- The data is made up; plans A–F do not exist.
- The trend is part of the Layer View.
