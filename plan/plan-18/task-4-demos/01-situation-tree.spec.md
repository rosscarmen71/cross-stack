# Spec: Which situation does a best-practices request get?

## Behaviors
- **Given** "compare … with best practice", **when** the request or its context holds a plan or idea, **then** the part gets best-practices with situation S1, and the result adds the gap table.
- **Given** "compare … with best practice" and no plan, **when** a human is calling, **then** the skill asks for the plan before any research starts, then uses S1.
- **Given** "compare … with best practice" and no plan, **when** an agent is calling, **then** nothing is asked, the part is S3 or S4 by its Research Scope, and the missing plan is listed under Assumptions.
- **Given** "X or Y" or "which should I", **when** the types are inferred, **then** the part gets best-practices and options with situation S2, and best-practices ends with a recommendation.
- **Given** "how is X usually built" or "how is X generally built", **when** the types are inferred, **then** the part gets best-practices with situation S3.
- **Given** "best practices for …" or "best practices in …", **when** the part is broad (a field, with no decision attached), **then** the part gets best-practices with situation S4.
- **Given** "best practices for …" or "best practices in …", **when** the part is narrow (one task, choice or problem), **then** the part gets best-practices with situation S3.
- **Given** "what do people usually do" or "brainstorming", **when** the types are inferred, **then** the part gets best-practices with situation S5.
- **Given** a request with none of these phrases, **when** the types are inferred, **then** today's rules apply unchanged, and a best-practices part without a situation gets S4 when broad and S3 when narrow.

## Rules
- When several phrases match, the first in this order wins: compare, X or Y, how built, best practice, brainstorm.
- Types the caller gives in `Outputs:` are always kept. These phrases only add types, and today's other inference rules still apply.
- The brief keeps exactly five items. Item 3 carries `situation: S<n>` beside the Research Scope of each part that has `best-practices`.
- Item 5 also lists the absolute path of `playbooks/templates/<type>.md` for each type that runs and has a template.
- The Research Agent may read the templates its brief lists, and still reads no other file.
- An agent caller is asked nothing.

## Examples
| Input | Expected output |
|-------|-----------------|
| "Compare my retry design with best practice", with the design in `Context:` | best-practices · situation: S1 |
| "Redis or Postgres for my job queue?" | best-practices, options · situation: S2 |
| "How are CLI plugin systems usually built?" | best-practices · situation: S3 |
| "Best practices in HTTP API design" | broad · best-practices · situation: S4 |
| "Best practice for storing passwords in my app" | narrow · best-practices · situation: S3 |
| "Brainstorming: what do people usually do for onboarding?" | best-practices · situation: S5 |
| "Does HTTP/2 guarantee ordering?" | `explanation`, as today, with no situation |

## Not shown in the demo
- The wording of the question that asks a human for the missing plan.
- Small wording changes such as "are" for "is" also match. The tree shows one form of each phrase.
