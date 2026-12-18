# Harbour product strategy

Harbour helps a theatre company coordinate work between rehearsals. A stage manager, touring electrician and visiting sound engineer may share a task without sharing a shift, a reliable connection or the same access rights. Their most costly mistake is acting on a promise that someone else believes has changed.

This is a fictional exercise. The product lead reviewed these synthetic records on 2026-10-06. They describe the desktop planning app and its shared workspace. No customers were surveyed and no performance results are claimed.

## Product choices

Start with one production and the handoff between two shifts. Keep conflicting commitments recoverable, make responsibility explicit and show guests only the work they need. A touring crew can use Harbour alongside its existing calendar. Ticket sales, payroll, public calendars and live stage safety controls are outside the product.

When speed conflicts with a recoverable handoff, preserve the information needed to resolve the handoff. When preserving a draft conflicts with lost access, ask for a retention decision before promising recovery. Those principles guide proposals. Only the [decision record](../decisions/README.md) and its linked cases establish accepted behaviour.

## Customers and jobs

Each row links the progress a person wants to make to the capability that helps them and the outcome to examine. JOB-1 is maintained in the [original rehearsal](../README.md).

| Customer and situation | Job | Capability | Outcome |
|---|---|---|---|
| Individual contributor returning from a basement with no signal | [JOB-1](../README.md) | Offline editing | OUT-1 |
| Individual contributor leaving before the next shift | JOB-2 Transfer a job without leaving a gap in responsibility | Assignment | OUT-1 |
| Individual contributor answering a late question | JOB-3 Leave the answer with the work it concerns | Collaboration | OUT-1 |
| Project lead preparing a run sheet | JOB-4 Identify work that cannot start yet | Project planning | OUT-2 |
| Project lead preparing repeated performances | JOB-5 Reuse a sound check without inheriting yesterday's completion | Recurring tasks | OUT-2 |
| Project lead checking progress during a network outage | JOB-6 Judge how current a report is | Reporting | OUT-2 |
| Workspace administrator inviting a contractor | JOB-7 Share one task without exposing the production | Access management | OUT-3 |
| Workspace administrator ending a contract | JOB-8 Stop further access to shared work | Access management | OUT-3 |
| External collaborator following a direct link | JOB-9 Find the assigned call without browsing private notes | Access management | OUT-3 |
| External collaborator handing in a correction | JOB-10 Explain a change to the crew with the right audience | Collaboration | OUT-3 |
| Integration developer replaying a failed import | JOB-11 Recover from a timeout without creating duplicate work | Integrations | OUT-2 |
| Integration developer supporting a calendar feed | JOB-12 Explain why a conflicting export stopped | Integrations | OUT-1 |

## Proposed evaluation measures

The measurement lead would review these over one four-week production run. These definitions have no baseline yet.

| ID | Measure and direction | Guard against |
|---|---|---|
| OUT-1 | Increase the share of initiated handoffs where both shifts independently name the same owner and due date by the next call. Count each handoff once and retain unanswered checks in the denominator. | Report response coverage and unresolved conflicts separately. Agreement can still be wrong. |
| OUT-2 | Reduce the share of scheduled checks that require manual correction before curtain. Count each occurrence once even after retries. | Audit a sample of apparently successful checks for omissions. Separate planned cancellations. |
| OUT-3 | Reduce the share of scripted access probes that return prohibited content. Count each role, resource and action combination once per build. | Report denied legitimate reads alongside the result. Any confirmed disclosure warrants investigation regardless of the average. |

See the [behaviour index](../concepts/README.md) and [delivery candidates](../roadmap/README.md) for what the team might change.
